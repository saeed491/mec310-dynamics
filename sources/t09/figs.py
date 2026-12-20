import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
NAVY="#1F3864"; BLUE="#2E5D9B"; RED="#C0392B"; GREEN="#2D6A1F"; GREY="#555555"; GOLD="#B8860B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5})
def arrow(ax,p,d,c,lab="",off=(0.05,0.05),fs=9.5,lw=1.8):
    ax.annotate("",xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw))
    if lab: ax.text(p[0]+d[0]+off[0],p[1]+d[1]+off[1],lab,color=c,fontsize=fs,fontweight="bold")
def save(fig,n): fig.tight_layout(); fig.savefig(n,dpi=220); plt.close(fig); print(n)
# 9-1 free-body diagram = kinetic diagram
fig,ax=plt.subplots(figsize=(5.8,2.4)); ax.set_xlim(-0.3,9.3); ax.set_ylim(-0.6,3.0); ax.set_aspect("equal"); ax.axis("off")
def body(cx):
    P=np.array([[-1.2,-0.6],[1.0,-0.8],[1.4,0.5],[-0.6,0.9]])+[cx,1.2]; ax.add_patch(Polygon(P,fc="#DDE6F0",ec="k")); ax.plot(cx,1.2,"P",color=GOLD,ms=10,mec="k"); ax.text(cx+0.1,1.32,"G",color=GOLD,fontweight="bold")
body(1.7); body(7.0)
arrow(ax,(0.5,0.6),(-0.4,-0.8),RED,"F₁",(-0.4,0)); arrow(ax,(3.1,1.7),(0.8,0.5),RED,"F₂"); arrow(ax,(1.7,1.2),(0,-1.0),RED,"W",(0.1,0.1)); arrow(ax,(1.1,2.1),(0.6,0.5),RED,"F₃",(-0.2,0.1))
ax.text(4.25,1.1,"=",fontsize=24,color=NAVY)
arrow(ax,(7.0,1.2),(1.3,0.4),BLUE,"mā",(0.05,0.05)); ax.annotate("",xy=(6.4,2.0),xytext=(7.6,2.05),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=0.5",color=GREEN,lw=1.8)); ax.text(6.75,2.55,"Īα",color=GREEN,fontweight="bold")
ax.text(0.2,-0.5,"Free-body diagram (external forces)",fontsize=8.5,color=RED); ax.text(5.6,-0.5,"Kinetic diagram (effective forces)",fontsize=8.5,color=BLUE)
save(fig,"fig9_1.png")
# 9-2 crate on trailer: sliding or tipping
fig,ax=plt.subplots(figsize=(5.6,2.6)); ax.set_xlim(-0.5,8.5); ax.set_ylim(-0.9,3.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((0,0),7,0.35,fc="#7F8C8D",ec="k")); [ax.add_patch(Circle((x,-0.35),0.35,fc="#333")) for x in (0.9,1.8,6.0)]
ax.add_patch(Rectangle((2.6,0.35),1.2,2.0,fc="#C8A165",ec="k")); ax.plot(3.2,1.35,"P",color=GOLD,ms=10,mec="k")
arrow(ax,(5.0,2.9),(1.6,0),NAVY,"a (trailer)",(0.1,0.1)); arrow(ax,(3.2,1.35),(0,-0.9),RED,"W",(0.1,0))
arrow(ax,(2.75,0.45),(0.9,0),RED,"F",(0.1,-0.05)); arrow(ax,(2.65,-0.75),(0,1.05),RED,"N",(-0.45,-0.75))
ax.text(4.0,1.8,"h = 2.0 m",fontsize=8.5); ax.text(2.7,2.45,"b = 1.2 m",fontsize=8.5)
ax.text(-0.4,3.3,"Tipping: N moves to the rear edge before the crate rotates",fontsize=8.5,color=NAVY)
save(fig,"fig9_2.png")
# 9-3 hinged hatch cover
fig,ax=plt.subplots(figsize=(5.6,2.6)); ax.set_xlim(-0.8,5.0); ax.set_ylim(-2.6,1.2); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-0.8,-2.6),0.8,2.6,fc="#BBB",ec="k")); ax.plot(0,0,"ko",ms=7); ax.text(-0.35,0.15,"O",fontsize=10,fontweight="bold")
ax.add_patch(Rectangle((0,-0.08),3.0,0.16,fc=BLUE,ec="k")); ax.plot(1.5,0,"P",color=GOLD,ms=10,mec="k"); ax.text(1.4,0.2,"G",color=GOLD,fontweight="bold")
th=np.radians(-50); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); P=np.array([[0,-0.08],[3,-0.08],[3,0.08],[0,0.08]])@R.T; ax.add_patch(Polygon(P,fc=BLUE,ec="k",alpha=0.3))
arrow(ax,(1.5,0),(0,-0.9),RED,"W",(0.1,0)); arrow(ax,(0,-0.5),(0,0.4),RED,"R",(-0.4,-0.1))
ax.annotate("",xy=(2.3,-1.6),xytext=(3.2,-0.3),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-0.3",color=GREEN,lw=1.8)); ax.text(3.2,-1.2,"α",color=GREEN,fontsize=12)
ax.text(0.3,0.75,"ΣM_O = I_O α,  I_O = Ī + m r̄²",fontsize=9,color=NAVY)
save(fig,"fig9_3.png")
# 9-4 rolling on an incline
fig,ax=plt.subplots(figsize=(5.6,2.7)); ax.set_xlim(-0.2,7.2); ax.set_ylim(-0.2,3.85); ax.set_aspect("equal"); ax.axis("off")
th=np.radians(22); ax.add_patch(Polygon([[0,0],[7,0],[0,7*np.tan(th)]],fc="#E8E8E8",ec="k"))
s=2.8; C=np.array([s*np.cos(th),7*np.tan(th)-s*np.sin(th)]); n=np.array([np.sin(th),np.cos(th)]); r=0.75; G=C+r*n
ax.add_patch(Circle(G,r,fc="#DDE6F0",ec="k",lw=1.5)); ax.plot(*G,"P",color=GOLD,ms=9,mec="k")
d=np.array([np.cos(th),-np.sin(th)])
arrow(ax,G,(0,-1.0),RED,"W",(0.08,0)); arrow(ax,C,-0.7*d,RED,"F",(-0.25,0.1)); arrow(ax,C,0.9*n,RED,"N",(-0.35,0.05)); arrow(ax,G+0.15*n,1.1*d,BLUE,"ā",(0.05,0.05))
ax.annotate("",xy=G+0.95*np.array([0.5,-0.6]),xytext=G+0.95*np.array([-0.4,0.7]),arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=-0.5",color=GREEN)); ax.text(G[0]+0.9,G[1]+0.6,"α",color=GREEN,fontsize=11)
ax.text(5.2,0.25,"θ",fontsize=11); ax.text(1.6,3.6,"Roll if F ≤ μ_s N; otherwise it slips and F = μ_k N",fontsize=8.5,color=NAVY)
save(fig,"fig9_4.png")
