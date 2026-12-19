import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch
NAVY="#1F3864"; BLUE="#2E5D9B"; RED="#C0392B"; GREEN="#2D6A1F"; GREY="#555555"; GOLD="#B8860B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5})
def arrow(ax,p,d,c,lab="",off=(0.05,0.05),fs=9.5,lw=1.8):
    ax.annotate("",xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw))
    if lab: ax.text(p[0]+d[0]+off[0],p[1]+d[1]+off[1],lab,color=c,fontsize=fs,fontweight="bold")
def save(fig,n): fig.tight_layout(); fig.savefig(n,dpi=220); plt.close(fig); print(n)
# 7-1 system of particles: external forces, internal pairs, mass centre
fig,ax=plt.subplots(figsize=(5.6,2.9)); ax.set_xlim(-0.5,6.5); ax.set_ylim(-1.1,3.3); ax.set_aspect("equal"); ax.axis("off")
P=np.array([[1,1],[3.2,2.6],[4.6,0.8]]); m=np.array([3,2,4.])
for (x,y),mm,n in zip(P,m,["1","2","3"]): ax.add_patch(Circle((x,y),0.13+0.04*mm,fc=BLUE,ec="k")); ax.text(x-0.15,y-0.55,f"m{n}",fontsize=9)
for i,j in [(0,1),(1,2),(0,2)]:
    d=P[j]-P[i]; u=d/np.linalg.norm(d)
    arrow(ax,P[i]+0.25*u,0.55*u,GREY,lw=1.2); arrow(ax,P[j]-0.25*u,-0.55*u,GREY,lw=1.2)
ax.text(2.0,2.2,"f₁₂",color=GREY); ax.text(2.6,1.05,"f₁₃",color=GREY); ax.text(4.05,1.9,"f₂₃",color=GREY)
arrow(ax,P[0],(-0.2,-0.95),RED,"F₁",(-0.35,0)); arrow(ax,P[1],(0.9,0.5),RED,"F₂"); arrow(ax,P[2],(1.0,-0.3),RED,"F₃")
G=(m[:,None]*P).sum(0)/m.sum(); ax.plot(*G,marker="P",ms=11,color=GOLD,mec="k"); ax.text(G[0]+0.15,G[1]+0.1,"G",color=GOLD,fontsize=11,fontweight="bold")
ax.text(-0.4,-0.95,"Internal forces (grey) cancel in pairs; only external forces (red) move G",fontsize=8.5,color=NAVY)
save(fig,"fig7_1.png")
# 7-2 steady stream on a vane
fig,ax=plt.subplots(figsize=(5.6,2.7)); ax.set_xlim(-0.5,6.5); ax.set_ylim(-0.3,3.2); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-0.4,0.9),1.0,0.5,fc="#999",ec="k")); ax.text(-0.35,0.55,"nozzle",fontsize=8.5)
ax.plot([0.6,3.6],[1.15,1.15],color="#2E86C1",lw=6,solid_capstyle="butt")
th=np.linspace(-np.pi/2,np.pi*0.17,50); c=np.array([3.6,2.15]); ax.plot(c[0]+1.0*np.cos(th),c[1]+1.0*np.sin(th),color="k",lw=3)
th2=np.linspace(-np.pi/2,np.pi*0.17,50); ax.plot(c[0]+0.88*np.cos(th2),c[1]+0.88*np.sin(th2),color="#2E86C1",lw=5)
end=c+0.88*np.array([np.cos(np.pi*0.17),np.sin(np.pi*0.17)]); arrow(ax,end,(-0.9,0.5),"#2E86C1",r"$v_B$",(-0.4,0.1))
arrow(ax,(1.2,1.6),(1.0,0),"#2E86C1",r"$v_A$",(0.05,0.08)); ax.plot([3.0,5.0,5.0,3.0,3.0],[0.85,0.85,3.1,3.1,0.85],"--",color=GOLD,lw=1); ax.text(5.05,2.9,"control\nvolume",color=GOLD,fontsize=8)
arrow(ax,(4.75,1.6),(1.0,-0.4),RED,"F on vane",(0.05,-0.3)); ax.text(-0.4,2.9,r"ΣF on the fluid = $\dot m\,(v_B - v_A)$",fontsize=9.5,color=NAVY)
save(fig,"fig7_2.png")
# 7-3 barge walk
fig,ax=plt.subplots(figsize=(5.6,2.2)); ax.set_xlim(-1,13); ax.set_ylim(-1.6,3.2); ax.set_aspect("equal"); ax.axis("off")
ax.fill_between([-1,13],-1.6,0,color="#BFD7EA")
for x0,c,al,lab in [(0,"#7F8C8D",0.35,"before"),(-1.0+0*1,"#7F8C8D",0.9,"after")]: pass
ax.add_patch(Polygon([[0,0.0],[10,0.0],[10.8,0.9],[-0.8,0.9]],fc="#BBB",ec="k",alpha=0.4)); ax.text(9.3,0.25,"before",fontsize=8,color=GREY)
ax.add_patch(Polygon([[-1,-0.1],[9,-0.1],[9.8,0.8],[-1.8,0.8]],fc="#7F8C8D",ec="k",alpha=0.85)); ax.text(0.2,0.2,"after",fontsize=8,color="w")
ax.add_patch(Circle((1,1.6),0.25,fc=RED,ec="k",alpha=0.35)); ax.plot([1,1],[0.9,1.35],color=RED,alpha=0.35,lw=3)
ax.add_patch(Circle((6,1.5),0.25,fc=RED,ec="k")); ax.plot([6,6],[0.8,1.25],color=RED,lw=3)
ax.annotate("",xy=(6,2.4),xytext=(1,2.4),arrowprops=dict(arrowstyle="-|>",color=RED)); ax.text(3.0,2.6,"person walks forward",color=RED,fontsize=8.5)
ax.annotate("",xy=(-1,-0.9),xytext=(0,-0.9),arrowprops=dict(arrowstyle="-|>",color=NAVY)); ax.text(0.3,-1.25,"barge moves back; G stays put",color=NAVY,fontsize=8.5)
save(fig,"fig7_3.png")
