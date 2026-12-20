import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch
NAVY="#1F3864"; BLUE="#2E5D9B"; RED="#C0392B"; GREEN="#2D6A1F"; GREY="#555555"; GOLD="#B8860B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5})
def arrow(ax,p,d,c,lab="",off=(0.05,0.05),fs=9.5,lw=1.8):
    ax.annotate("",xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw))
    if lab: ax.text(p[0]+d[0]+off[0],p[1]+d[1]+off[1],lab,color=c,fontsize=fs,fontweight="bold")
def save(fig,n): fig.tight_layout(); fig.savefig(n,dpi=220); plt.close(fig); print(n)
def plate(ax,c,ang,col,alpha=1.0):
    pts=np.array([[-0.6,-0.3],[0.6,-0.3],[0.6,0.3],[-0.6,0.3]]); R=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]])
    P=pts@R.T+c; ax.add_patch(Polygon(P,fc=col,ec="k",alpha=alpha)); return P
# 8-1 three kinds of plane motion
fig,axs=plt.subplots(1,3,figsize=(7.2,2.4))
for ax,t in zip(axs,["Translation","Rotation about a fixed axis","General plane motion"]):
    ax.set_xlim(-1,3.4); ax.set_ylim(-1.2,1.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t,fontsize=9.5,color=NAVY)
a=axs[0]; plate(a,(0,0),0.3,"#BBB",0.5); plate(a,(2.2,1.0),0.3,BLUE)
for p in [(-0.6,-0.3),(0.6,0.3)]:
    R=np.array([[np.cos(0.3),-np.sin(0.3)],[np.sin(0.3),np.cos(0.3)]]); q=R@np.array(p); arrow(a,q,(2.2,1.0),RED,lw=1.2)
a.text(-0.9,-1.1,"every line keeps its direction",fontsize=7.5)
a=axs[1]; O=np.array([0.2,-0.5]); a.plot(*O,"ko",ms=5); a.text(O[0]-0.35,O[1]-0.35,"O",fontsize=9)
for ang,col,al in [(0.2,"#BBB",0.5),(1.0,BLUE,1)]:
    R=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]]); c=O+R@np.array([1.4,0]); plate(a,c,ang,col,al); a.plot([O[0],c[0]],[O[1],c[1]],"k--",lw=0.8)
th=np.linspace(0.2,1.0,30); a.plot(O[0]+1.0*np.cos(th),O[1]+1.0*np.sin(th),color=RED); a.text(1.1,0.3,"θ",color=RED,fontsize=11)
a.text(-0.9,-1.1,"points move on circles about O",fontsize=7.5)
a=axs[2]; plate(a,(0.2,0.0),0.0,"#BBB",0.5); plate(a,(2.3,0.9),0.9,BLUE)
a.annotate("",xy=(2.3,0.9),xytext=(0.2,0.0),arrowprops=dict(arrowstyle="-|>",color=RED,lw=1.2)); a.text(-0.9,-1.1,"= translation + rotation",fontsize=7.5)
save(fig,"fig8_1.png")
# 8-2 slider crank: relative velocity
fig,ax=plt.subplots(figsize=(5.6,2.6)); ax.set_xlim(-1.3,4.6); ax.set_ylim(-1.55,1.6); ax.set_aspect("equal"); ax.axis("off")
r,l,th=1.0,3.0,np.radians(60); A=np.array([r*np.cos(th),r*np.sin(th)]); phi=np.arcsin(r*np.sin(th)/l); B=np.array([A[0]+l*np.cos(phi),0])
ax.add_patch(Circle((0,0),r,fill=False,ls=":",ec=GREY)); ax.plot([0,A[0]],[0,A[1]],color=NAVY,lw=5,solid_capstyle="round"); ax.plot([A[0],B[0]],[A[1],0],color=BLUE,lw=4,solid_capstyle="round")
ax.add_patch(Rectangle((B[0]-0.35,-0.25),0.7,0.5,fc="#999",ec="k")); ax.plot([1.6,4.6],[-0.3,-0.3],color="k",lw=1); ax.plot([1.6,4.6],[0.3,0.3],color="k",lw=1)
for P,n in [((0,0),"O"),(A,"A"),(B,"B")]: ax.plot(*P,"ko",ms=5); ax.text(P[0]-0.1,P[1]+0.18,n,fontsize=10,fontweight="bold")
vA=0.9*np.array([-np.sin(th),np.cos(th)]); arrow(ax,A,vA,RED,r"$v_A$",(-0.35,0.05))
arrow(ax,B,(-1.0,0),RED,r"$v_B$",(-0.1,-0.35)); ax.annotate("",xy=(0.45,0.45),xytext=(0.6,-0.1),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=0.5",color=GREEN)); ax.text(0.65,-0.45,"ω",color=GREEN,fontsize=11)
ax.text(-1.25,-1.45,r"$\mathbf{v}_B = \mathbf{v}_A + \omega_{AB}\,\mathbf{k}\times\mathbf{r}_{B/A}$   (B can only move along the guide)",fontsize=9,color=NAVY)
save(fig,"fig8_2.png")
# 8-3 instantaneous centre
fig,ax=plt.subplots(figsize=(5.6,3.0)); ax.set_xlim(-0.6,5.6); ax.set_ylim(-0.4,3.3); ax.set_aspect("equal"); ax.axis("off")
A=np.array([4.2,0.3]); B=np.array([0.8,2.4]); I=np.array([4.2,2.4]) ; # ends of a bar: A on floor moving right, B on wall moving down
ax.plot([0.5,0.5],[0,3.2],color="k",lw=2); ax.plot([0.5,5.5],[0.0,0.0],color="k",lw=2)
ax.plot([A[0],0.8],[A[1],2.4],color=BLUE,lw=5,solid_capstyle="round")
for P,n in [(A,"A"),((0.8,2.4),"B")]: ax.plot(*P,"ko",ms=5); ax.text(P[0]+0.1,P[1]-0.3,n,fontsize=10,fontweight="bold")
arrow(ax,A,(0.9,0),RED,r"$v_A$",(0.05,0.05)); arrow(ax,(0.8,2.4),(0,-0.7),RED,r"$v_B$",(0.08,0.1))
ax.plot([A[0],A[0]],[A[1],2.9],":",color=GOLD,lw=1.5); ax.plot([0.8,4.8],[2.4,2.4],":",color=GOLD,lw=1.5)
ax.plot(*I,"o",color=GOLD,ms=9,mec="k"); ax.text(I[0]+0.12,I[1]+0.12,"I",color=GOLD,fontsize=12,fontweight="bold")
ax.text(1.3,2.75,"⊥ to v_B",color=GOLD,fontsize=8); ax.text(4.3,1.4,"⊥ to v_A",color=GOLD,fontsize=8)
ax.text(-0.5,-0.35,"Each velocity is perpendicular to the line from I: v = ω × (distance from I)",fontsize=8.5,color=NAVY)
save(fig,"fig8_3.png")
# 8-4 rolling wheel velocities and contact acceleration
fig,ax=plt.subplots(figsize=(5.6,2.7)); ax.set_xlim(-2.2,3.6); ax.set_ylim(-0.3,2.5); ax.set_aspect("equal"); ax.axis("off")
R=1.0; G=np.array([0,R]); ax.add_patch(Circle(G,R,fc="#DDE6F0",ec="k",lw=1.5)); ax.plot([-2.2,3.6],[0,0],color="k",lw=1.5)
for ang in np.radians([90,45,0,-45,135,180]):
    P=G+R*np.array([np.cos(ang),np.sin(ang)]); rv=P-np.array([0,0]); v=0.55*np.array([rv[1],-rv[0]]); arrow(ax,P,v,RED,lw=1.4)
arrow(ax,G,(0.55,0),RED,r"$v_G$",(0.05,0.05)); ax.plot(0,0,"o",color=GOLD,ms=8,mec="k"); ax.text(0.1,-0.25,"C = I",color=GOLD,fontsize=10,fontweight="bold")
ax.text(1.4,2.2,r"$v_{top} = 2v_G$",color=RED,fontsize=9); ax.text(1.4,1.85,r"$v_C = 0$, but $a_C = r\omega^2$ (up)",color=NAVY,fontsize=9)
ax.annotate("",xy=(0.4,1.75),xytext=(-0.4,1.75),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-0.4",color=GREEN)); ax.text(-0.05,2.12,"ω",color=GREEN,fontsize=11)
save(fig,"fig8_4.png")
