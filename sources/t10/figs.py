import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
NAVY="#1F3864"; BLUE="#2E5D9B"; RED="#C0392B"; GREEN="#2D6A1F"; GREY="#555555"; GOLD="#B8860B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5})
def arrow(ax,p,d,c,lab="",off=(0.05,0.05),fs=9.5,lw=1.8):
    ax.annotate("",xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw))
    if lab: ax.text(p[0]+d[0]+off[0],p[1]+d[1]+off[1],lab,color=c,fontsize=fs,fontweight="bold")
def save(fig,n): fig.tight_layout(); fig.savefig(n,dpi=220); plt.close(fig); print(n)
# 10-1 KE = translation + rotation
fig,ax=plt.subplots(figsize=(5.8,2.2)); ax.set_xlim(-1.3,9.6); ax.set_ylim(-0.3,2.4); ax.set_aspect("equal"); ax.axis("off")
for cx,lab in [(0.2,"rolling"),(3.9,"translation"),(7.6,"rotation about G")]:
    ax.add_patch(Circle((cx,1.0),0.9,fc="#DDE6F0",ec="k")); ax.plot(cx,1.0,"P",color=GOLD,ms=8,mec="k"); ax.text(cx-0.7,-0.2,lab,fontsize=8.5,color=NAVY)
arrow(ax,(0.2,1.0),(0.9,0),RED,"v̄",(0.05,0.08)); ax.annotate("",xy=(0.6,1.85),xytext=(-0.4,1.85),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-0.4",color=GREEN)); ax.text(0.0,2.2,"ω",color=GREEN)
ax.text(1.65,0.9,"=",fontsize=20,color=NAVY); ax.text(5.35,0.9,"+",fontsize=20,color=NAVY)
arrow(ax,(3.9,1.0),(0.9,0),RED,"v̄",(0.05,0.08)); ax.text(3.2,0.3,"½mv̄²",color=RED,fontsize=10)
ax.annotate("",xy=(8.0,1.85),xytext=(7.0,1.85),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-0.4",color=GREEN)); ax.text(7.2,0.3,"½Īω²",color=GREEN,fontsize=10)
save(fig,"fig10_1.png")
# 10-2 slewing crane: load pulled in
fig,ax=plt.subplots(figsize=(5.6,2.6)); ax.set_xlim(-1.5,10); ax.set_ylim(-0.5,4.0); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-0.8,0),1.6,2.2,fc="#BBB",ec="k")); ax.plot([0,0],[-0.3,3.6],"k-.",lw=1); ax.text(0.1,3.55,"slewing axis",fontsize=8)
ax.plot([0,9.5],[2.6,2.6],color=NAVY,lw=6); ax.add_patch(Rectangle((8.4,2.35),0.6,0.5,fc=GOLD,ec="k")); ax.plot([8.7,8.7],[2.35,1.2],"k-",lw=1); ax.add_patch(Rectangle((8.2,0.6),1.0,0.6,fc=RED,ec="k",alpha=0.85))
ax.add_patch(Rectangle((3.9,2.35),0.6,0.5,fc=GOLD,ec="k",alpha=0.35)); ax.plot([4.2,4.2],[2.35,1.2],"k-",lw=1,alpha=0.35); ax.add_patch(Rectangle((3.7,0.6),1.0,0.6,fc=RED,ec="k",alpha=0.3))
ax.annotate("",xy=(4.8,3.2),xytext=(8.3,3.2),arrowprops=dict(arrowstyle="-|>",color=RED)); ax.text(5.6,3.35,"trolley moves in",color=RED,fontsize=8.5)
ax.annotate("",xy=(0.9,0.5),xytext=(-0.9,0.5),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=0.4",color=GREEN)); ax.text(1.0,0.2,"ω grows: (I + mr²)ω = const",color=GREEN,fontsize=8.5)
save(fig,"fig10_2.png")
# 10-3 pendulum impact tester
fig,ax=plt.subplots(figsize=(5.6,2.8)); ax.set_xlim(-2.0,4.0); ax.set_ylim(-1.7,0.5); ax.set_aspect("equal"); ax.axis("off")
ax.plot(0,0,"ko",ms=7); ax.text(0.1,0.12,"O",fontweight="bold"); ax.plot([-0.6,0.6],[0.1,0.1],color="k",lw=3)
ax.plot([0,-1.2*np.sin(np.radians(-90))*0],[0,-1.2],color=BLUE,lw=7,solid_capstyle="round")
ax.plot([0,-1.2],[0,0],color=BLUE,lw=7,alpha=0.25,solid_capstyle="round"); ax.text(-1.9,0.15,"released\nhorizontal",fontsize=8,color=GREY)
ax.add_patch(Rectangle((0.08,-1.45),0.55,0.5,fc=RED,ec="k")); ax.plot([-1.5,3.8],[-1.45,-1.45],"k",lw=1.5)
ax.annotate("",xy=(-0.35,-1.15),xytext=(-1.05,-0.55),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=0.25",color=GREEN)); ax.text(-1.2,-1.0,"ω₁",color=GREEN)
arrow(ax,(0.8,-1.2),(0.9,0),RED,"v₂",(0.05,0.08)); ax.text(1.0,-0.45,"H_O conserved during impact;\ne relates the contact-point speeds",fontsize=8.5,color=NAVY)
save(fig,"fig10_3.png")
# 10-4 wheel hitting a kerb
fig,ax=plt.subplots(figsize=(5.6,2.6)); ax.set_xlim(-1.6,3.6); ax.set_ylim(-0.2,2.45); ax.set_aspect("equal"); ax.axis("off")
r=1.0; h=0.3; xP=np.sqrt(r**2-(r-h)**2); G=np.array([0,r]); P=np.array([xP,h])
ax.fill_between([-1.6,xP],-0.2,0,color="#CCC"); ax.add_patch(Rectangle((xP,-0.2),3.0,h+0.2,fc="#999",ec="k"))
ax.add_patch(Circle(G,r,fc="#DDE6F0",ec="k")); ax.plot(*G,"P",color=GOLD,ms=9,mec="k"); ax.plot(*P,"o",color=RED,ms=8,mec="k"); ax.text(P[0]+0.08,P[1]+0.08,"P",color=RED,fontweight="bold")
arrow(ax,G,(0.8,0),RED,"v₁",(0.05,0.08)); ax.plot([G[0]-1.3,P[0]+0.3],[h,h],":",color=GREY); ax.annotate("",xy=(P[0]+1.2,h),xytext=(P[0]+1.2,0),arrowprops=dict(arrowstyle="<->",color=GREY)); ax.text(P[0]+1.3,0.1,"h",fontsize=10)
ax.text(-1.5,2.25,"Impulse at P has no moment about P → H_P conserved",fontsize=8.5,color=NAVY)
save(fig,"fig10_4.png")
