import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Arc
NAVY="#1F3864"; BLUE="#2E5D9B"; RED="#C0392B"; GREEN="#2D6A1F"; GREY="#555555"; GOLD="#B8860B"; PURP="#6C3483"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5})
def arrow(ax,p,d,c,lab="",off=(0.1,0.1),fs=9.5,lw=1.8,ha="left"):
    ax.annotate("",xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw))
    if lab: ax.text(p[0]+d[0]+off[0],p[1]+d[1]+off[1],lab,color=c,fontsize=fs,fontweight="bold",ha=ha)
def save(fig,n): fig.tight_layout(); fig.savefig(n,dpi=220); plt.close(fig); print(n)

# 1 STS crane
fig,ax=plt.subplots(figsize=(5.6,2.9)); ax.set_xlim(-2,42); ax.set_ylim(-6,26); ax.set_aspect("equal"); ax.axis("off")
ax.plot([-2,42],[22,22],color="k",lw=4); ax.add_patch(Rectangle((8,22),5,2.4,fc="#F1C40F",ec="k")); ax.text(10.5,24.8,"trolley 30 t",ha="center",fontsize=8.5)
th=np.radians(12); top=np.array([10.5,22]); L=16; P=top+L*np.array([np.sin(th),-np.cos(th)])
ax.plot([top[0],P[0]],[top[1],P[1]],"k",lw=1.2); ax.plot([10.5,10.5],[22,5],"--",color=GREY,lw=0.7)
ax.add_patch(Rectangle((P[0]-3,P[1]-2.6),6,2.6,fc=RED,ec="k",alpha=0.85)); ax.text(P[0],P[1]-1.6,"40 t",ha="center",color="w",fontsize=8.5)
ax.add_patch(Arc(top,7,7,theta1=270,theta2=282,color=GOLD)); ax.text(11.4,17.2,"θ",color=GOLD,fontsize=11)
arrow(ax,(14,20.5),(6,0),BLUE,"a(t)",(0.3,-0.4)); ax.text(5,13,"L = 10–35 m",fontsize=8.5,color=NAVY)
ax.annotate("",xy=(40,-3),xytext=(10.5,-3),arrowprops=dict(arrowstyle="<|-|>",lw=0.9)); ax.text(25,-5.2,"travel 30 m",ha="center",fontsize=8.5)
save(fig,"fig_p1.png")

# 2 berthing
fig,ax=plt.subplots(figsize=(5.6,2.9)); ax.set_xlim(-2,30); ax.set_ylim(-6,12); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-2,-3),32,2.2,fc="#BBB",ec="k")); ax.text(14,-2.2,"quay",ha="center")
for x0 in (6,20): ax.add_patch(Rectangle((x0-1,-0.8),2,1.2,fc="#333",ec="k"))
ax.text(6,0.8,"fender",ha="center",fontsize=8)
hull=Polygon([[0,1.6],[25,1.6],[28,4.5],[25,7.5],[0,7.5]],fc="#7F8C8D",ec="k",alpha=0.9); ax.add_patch(hull); ax.plot(12.5,4.5,"ko"); ax.text(12.8,4.9,"G",fontsize=9)
arrow(ax,(18,11),(0,-2.8),RED,"v = 0.10–0.25 m/s",(0.4,1.6)); ax.plot([6,12.5],[1.6,4.5],"--",color=GOLD,lw=0.9); ax.text(8.2,3.3,"R",color=GOLD)
ax.text(-1.5,-5.2,"Plan view: 60 000 t ship, L = 250 m (not to scale)",fontsize=8.5,color=NAVY)
save(fig,"fig_p2.png")

# 3 lifeboat (free-fall lifeboat on a stern ramp)
fig,ax=plt.subplots(figsize=(5.6,3.1)); ax.set_xlim(-12,22); ax.set_ylim(-4,28); ax.set_aspect("equal"); ax.axis("off")
ax.fill_between([-12,22],-4,0,color="#BFD7EA"); ax.text(18,-2.6,"sea",color=BLUE,fontsize=8.5,ha="center")
ax.add_patch(Polygon([[-12,-3],[0,-3],[0,17],[-12,17]],fc="#7F8C8D",ec="k"))          # stern of the ship
ax.add_patch(Rectangle((-11,17),5,4.5,fc="#AAB7B8",ec="k"))                            # superstructure
th=np.radians(35); E=np.array([0,20.0]); u=np.array([np.cos(th),-np.sin(th)]); S=E-6*u
ax.plot([S[0],E[0]],[S[1],E[1]],"k",lw=3)                                             # ramp
for p in (S+1.0*u, S+4.0*u): ax.plot([p[0],p[0]],[p[1],17],color="#555",lw=1.2)       # ramp supports
nrm=np.array([np.sin(th),np.cos(th)]); c0=S+0.8*u+0.15*nrm
boat=[c0,c0+3.4*u,c0+3.4*u+1.3*nrm+0.4*u,c0+1.6*nrm-0.2*u]
ax.add_patch(Polygon(boat,closed=True,fc="#E67E22",ec="k",lw=1))
ax.add_patch(Arc(E,4,4,theta1=145,theta2=180,color=GOLD)); ax.text(-3.6,19.2,"35°",color=GOLD,fontsize=8.5)
t=np.linspace(0,1.61,50); vx=7.92*np.cos(th); vy=-7.92*np.sin(th); ax.plot(vx*t,20+vy*t-4.905*t**2,":",color=BLUE,lw=1.5)
ax.annotate("",xy=(14,0),xytext=(14,20),arrowprops=dict(arrowstyle="<|-|>",lw=0.9)); ax.plot([0,14.5],[20,20],"--",color=GREY,lw=0.6); ax.text(14.4,10,"20 m",fontsize=8.5)
ax.text(-11.5,25.5,r"8 t lifeboat, ramp 6 m at 35°, $\mu_k$ = 0.05",fontsize=8.5,color=NAVY)
save(fig,"fig_p3.png")

# 4 slider-crank
fig,ax=plt.subplots(figsize=(5.4,2.4)); ax.set_xlim(-0.35,1.25); ax.set_ylim(-0.32,0.36); ax.set_aspect("equal"); ax.axis("off")
r=0.2; Lc=0.8; th=np.radians(40); Bp=r*np.array([np.cos(th),np.sin(th)]); xp=r*np.cos(th)+np.sqrt(Lc**2-(r*np.sin(th))**2)
ax.add_patch(Circle((0,0),r,fill=False,ec=GREY,ls="--")); ax.plot([0,Bp[0]],[0,Bp[1]],color=NAVY,lw=4); ax.plot([Bp[0],xp],[Bp[1],0],color=BLUE,lw=4)
ax.add_patch(Rectangle((xp-0.06,-0.09),0.18,0.18,fc="#999",ec="k")); ax.plot([0.75,1.2],[0.11,0.11],"k",lw=1); ax.plot([0.75,1.2],[-0.11,-0.11],"k",lw=1)
ax.plot(0,0,"ko"); ax.add_patch(Arc((0,0),0.15,0.15,theta1=0,theta2=40,color=GOLD)); ax.text(0.08,0.02,"θ",color=GOLD)
ax.text(0.05,0.13,"r = 0.2 m",fontsize=8.5,color=NAVY); ax.text(0.45,0.12,"l = 0.8 m",fontsize=8.5,color=BLUE); ax.text(0.95,0.14,"piston 50 kg",fontsize=8.5)
arrow(ax,(1.15,0),(-0.12,0),RED,"gas force",(0.13,-0.07),fs=8.5); ax.text(-0.33,-0.29,"600 rpm (300–750)",fontsize=8.5,color=NAVY)
save(fig,"fig_p4.png")

# 5 level-luffing linkage (crossed, x2.5)
k=2.5; A=np.array([0,0.]); D=np.array([8.0*k,0]); la=lb=10.0*k; lc=4.0*k
def pose(phi):
    B=A+la*np.array([np.cos(phi),np.sin(phi)]); d=np.linalg.norm(D-B); a_=(lc**2-lb**2+d**2)/(2*d); h=np.sqrt(lc**2-a_**2); P=B+a_*(D-B)/d; nn=np.array([-(D-B)[1],(D-B)[0]])/d
    C=min([P+h*nn,P-h*nn],key=lambda c:c[0]-B[0]); return B,C,(B+C)/2
fig,ax=plt.subplots(figsize=(5.6,3.0)); ax.set_xlim(-4,26); ax.set_ylim(-3,28); ax.set_aspect("equal"); ax.axis("off")
Hs=np.array([pose(np.radians(p))[2] for p in np.linspace(40,80,60)]); ax.plot(Hs[:,0],Hs[:,1],":",color=RED,lw=1.5)
B,C,H=pose(np.radians(60))
ax.plot([A[0],B[0]],[A[1],B[1]],color=NAVY,lw=3); ax.plot([D[0],C[0]],[D[1],C[1]],color=BLUE,lw=3); ax.plot([B[0],C[0]],[B[1],C[1]],color=GREEN,lw=4)
for P_,lab in [(A,"A"),(D,"D"),(B,"B"),(C,"C")]: ax.plot(*P_,"ko",ms=4); ax.text(P_[0]+0.5,P_[1]+0.5,lab,fontsize=9)
ax.plot([H[0],H[0]],[H[1],H[1]-4],"k",lw=1); ax.add_patch(Rectangle((H[0]-1.2,H[1]-6),2.4,2,fc=RED,ec="k")); ax.text(H[0]+1.6,H[1]-5.5,"25 t",fontsize=8.5)
ax.plot([-3,24],[0,0],color="k",lw=3); ax.text(9,-2.5,"AD = 20 m, AB = DC = 25 m, BC = 10 m, hook at midpoint of BC",ha="center",fontsize=8)
ax.add_patch(Arc(A,6,6,theta1=0,theta2=60,color=GOLD)); ax.text(3.2,1.2,"φ",color=GOLD,fontsize=11)
save(fig,"fig_p5.png")
