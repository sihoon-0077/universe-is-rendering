import json, math, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, Rectangle
import mpmath
kr=[f for f in fm.findSystemFonts() if 'NotoSansCJK' in f and 'Regular' in f]
for f in kr: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'Noto Sans CJK KR','axes.unicode_minus':False,'font.size':9})
S=json.load(open('snaps.json'))
N=64
def ramp(e):
    t=math.sqrt(min(31,round(31*math.log1p(e)/math.log1p(120)))/31)
    return ((42+t*188)/255,(143+t*112)/255,(150+t*103)/255)
fig,axs=plt.subplots(1,3,figsize=(7.2,2.75),dpi=300)
titles={'g0':'(a) 중력 결합 없음 (g = 0)','g1':'(b) 기본값 (g = 1)','pubg':'(c) 배그 모드 (g = 1)'}
for ax,k in zip(axs,['g0','g1','pubg']):
    s=S[k]; ax.set_facecolor('#08102a'); ax.add_patch(Rectangle((0,0),N,N,color='#08102a'))
    for i in range(N*N):
        x,y=i%N,i//N
        if not s['st'][i]:
            ax.add_patch(Rectangle((x+.32,y+.32),.36,.36,color=(59/255,79/255,216/255,.35),lw=0)); continue
        if s['bh'][i]:
            ax.add_patch(Rectangle((x,y),1,1,color='black',lw=0)); ax.add_patch(Circle((x+.5,y+.5),.75,fill=False,ec='#e8452c',lw=.7)); continue
        c=ramp(s['E'][i]) if s['E'][i]>0 else '#17245c'
        ax.add_patch(Rectangle((x+.08,y+.08),.84,.84,color=c,lw=0))
    ax.add_patch(Circle((s['ox'],s['oy']),s['R'],fill=False,ec='#f7e463',lw=1,ls=(0,(3,2))))
    ax.add_patch(Circle((s['ox'],s['oy']),.6,color='#f7e463'))
    ax.set_xlim(0,N); ax.set_ylim(N,0); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_color('#26357a')
    ax.set_title(titles[k],fontsize=9,pad=4)
plt.tight_layout(pad=.4); plt.savefig('fig1.png'); plt.close()

# fig2
b=np.linspace(1.03,4,400)
z=np.array([float(mpmath.zeta(x)) for x in b]); me=np.array([float(-mpmath.zeta(x,derivative=1)/mpmath.zeta(x)) for x in b])
pts={1.25:(0.2169275,3.4680630),2:(0.60651,0.5707334),3.2:(0.85674,0.1346188)}
fig,axs=plt.subplots(1,2,figsize=(7.2,2.7),dpi=300)
ink='#13182b'; mute='#5b6280'; acc='#2a6fdb'; mk='#d6452c'
for ax in axs:
    ax.axvline(1,color=mute,ls=(0,(3,3)),lw=.8)
    for sp in ['top','right']: ax.spines[sp].set_visible(False)
    for sp in ['left','bottom']: sp_=ax.spines[sp]; sp_.set_color(mute); sp_.set_linewidth(.6)
    ax.tick_params(colors=mute,width=.6); ax.grid(axis='y',color='#e3e6ef',lw=.6); ax.set_axisbelow(True)
    ax.set_xlim(.9,4.05); ax.set_xlabel('β = 1/T',color=ink)
axs[0].plot(b,z,color=acc,lw=1.8,label='이론 ζ(β)')
axs[0].set_yscale('log'); axs[0].set_ylim(1,40); axs[0].set_yticks([1,2,5,10,20]); axs[0].set_yticklabels(['1','2','5','10','20'])
axs[0].plot(list(pts),[1/v[0] for v in pts.values()],'o',ms=5,color=mk,mec='white',mew=.8,label='표본: 1 / P(n = 1)')
axs[0].set_title('(a) 분배함수 ζ(β)',fontsize=9,loc='left',color=ink)
axs[0].text(1.22,26,'← β = 1에서 발산',color=mute,fontsize=8)
axs[0].legend(frameon=False,fontsize=8,loc='upper right')
axs[1].plot(b,me,color=acc,lw=1.8,label='이론 −ζ′(β)/ζ(β)')
axs[1].plot(list(pts),[v[1] for v in pts.values()],'o',ms=5,color=mk,mec='white',mew=.8,label='표본 평균 ln n')
axs[1].set_ylim(0,8); axs[1].set_title('(b) 평균 에너지 E[ln n]',fontsize=9,loc='left',color=ink)
axs[1].legend(frameon=False,fontsize=8,loc='upper right')
plt.tight_layout(pad=.5); plt.savefig('fig2.png'); plt.close()
print('ok')
