"""Figure of the companion text nature.md: freezing coupling against the reset rate, and probability of fields with a soft mirror mode."""
import re, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, '..'); from figures import BLUE, ORANGE, AQUA, INK, SOFT, GRID, clean
F=1/np.sqrt(1.37); rho=np.array([2,4,6,8])
S={"S⁵ × S³":(BLUE,"o",[.516,.675,.776,.857]),"S⁹":(ORANGE,"^",[.475,.628,.728,np.nan]),"S⁵, colour only":(AQUA,"s",[.423,.553,.630,.712])}
def main(bad,out):
    f,(a,b)=plt.subplots(1,2,figsize=(10.6,4.3),gridspec_kw=dict(wspace=.28)); a.axhspan(.541,.568,color="#dfe9f7",zorder=0); a.text(1.75,.585,"nature",color=SOFT,fontsize=10,ha="left",va="bottom")
    for n,(c,m,y) in S.items():
        y=np.array(y)*F; a.plot(rho,y,m+"-",color=c,lw=2,ms=8,mec="white",mew=1.5,label=n)
    a.plot([2,4,8],[.0311,.0416,.0535],"D-",color=SOFT,lw=2,ms=7,mec="white",mew=1.5,label="rule of the source paper, SU(5)")
    a.set_xlim(1.6,8.4); a.set_ylim(0,.86); a.set_xticks(rho); clean(a); a.set_xlabel("rate of resets, in units of 1/a"); a.set_ylabel("freezing coupling g"); h,l=a.get_legend_handles_labels(); a.legend(h,l,frameon=False,loc="lower right",bbox_to_anchor=(1.,.1),labelcolor=INK,fontsize=9)
    R={}
    for line in open(bad):
        k="S⁹" if " S9 " in line else "S⁵ × S³"; R.setdefault(k,[]).append({float(x):float(p) for x,p in re.findall(r"P\(<([\d.]+)\)=([\d.e+-]+)",line)})
    for k,c,m in (("S⁹",ORANGE,"^"),("S⁵ × S³",BLUE,"o")):
        th=sorted({x for r in R[k] for x in r}); X=[x for x in th if sum(x in r for r in R[k])>=2]
        for r in R[k]: b.plot(sorted(r),[r[x] for x in sorted(r)],m,color=c,ms=4,alpha=.35,mec="none")
        b.plot(X,[np.exp(np.mean([np.log(r[x]) for r in R[k] if x in r])) for x in X],m+"-",color=c,lw=2,ms=8,mec="white",mew=1.5,label=k)
    b.set_yscale("log"); b.axvline(.04,color=SOFT,lw=1.5,dashes=(4,2.7)); b.text(.045,3e-3,"needed:\nabove 0.04",color=SOFT,fontsize=10,va="top"); b.set_xlim(.02,.27); b.set_ylim(1e-13,1); clean(b); b.set_xlabel("smallest singular value of the pairing matrix below …"); b.set_ylabel("probability per box of 27 random rotors"); b.legend(frameon=False,loc="lower right",labelcolor=INK)
    f.savefig(out+".png",dpi=170,bbox_inches="tight",facecolor="white")
if __name__=="__main__": main(sys.argv[1] if len(sys.argv)>1 else "data/bad_fields.txt",sys.argv[2] if len(sys.argv)>2 else "../../nature")
