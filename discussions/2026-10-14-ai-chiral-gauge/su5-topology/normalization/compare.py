"""Plot §11 values from parity.py and lattice.py. Run with matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

fig,ax=plt.subplots(figsize=(7,2.7),layout="constrained")
ink,blue,rust="#17374D","#056977","#A64720"
n=np.array([3,4,5,6,7,8,9])
raw=np.array([.395942284013,.354400261897,.338646395707,.371085471149,
              .432681330897,.501646227697,.565332636098])
shift=np.array([.399332363355,.503150948976,.554363466867])
for y,c in [(.405760576371,rust),(.559644594443,blue)]:
    ax.axhline(y,xmax=.85,color=c,lw=1,ls=(0,(4,3)))
    ax.text(9.1,y,f'{y:.4f}',color=c,va="center",fontsize=9)
ax.plot([4,6,8],shift,"s-",color=blue,label=r"Shift $1/4$")
ax.plot(n,raw-np.log(n)/6,"o-",color=rust,label=r"Zero shift, subtract $\log(n)/6$")
ax.set(xlim=(2.8,10.15),ylim=(0,.63),xticks=n,xlabel=r"Matter sites per axis $n$",
       ylabel="Log ratio for one weight")
ax.spines[['right','top']].set_visible(False)
ax.tick_params(colors=ink,labelsize=9)
ax.legend(frameon=False,loc="center",bbox_to_anchor=(.51,.48),fontsize=9,ncol=2)
fig.savefig('compare.png',dpi=220)
