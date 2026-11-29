"""Reproduce the portfolio figures from the archived report tables and LIG workbook."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import ttest_rel, f
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white'})
navy='#17324d';teal='#008c91';gray='#9aabb8'
m=pd.read_csv(R/'data/running_motion.csv');d=pd.read_csv(R/'data/fluid_dispersion.csv')
fig,axs=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
for ax,df,a,b,unit,title in [(axs[0],m,'predicate_mm','prototype_mm','Mean displacement (mm)','Less movement during running'),(axs[1],d,'predicate_px','prototype_px','Vertical dispersion (pixels)','Fluid-motion characterization')]:
    for _,r in df.iterrows(): ax.plot([0,1],[r[a],r[b]],color=gray,alpha=.7,lw=1.2)
    ax.scatter(np.zeros(len(df)),df[a],color=navy,s=48,zorder=3,label='Predicate')
    ax.scatter(np.ones(len(df)),df[b],color=teal,s=48,zorder=3,label='Prototype')
    ax.plot([0,1],[df[a].mean(),df[b].mean()],color=teal,lw=3,marker='D',markersize=8,label='Mean')
    ax.set(xticks=[0,1],xticklabels=['Predicate','Prototype'],ylabel=unit,title=title,xlim=(-.3,1.3))
    ax.grid(axis='y',alpha=.15);ax.legend(frameon=False,fontsize=9)
fig.suptitle('PEEcekeepers | Paired prototype testing',fontsize=17,fontweight='bold',color=navy)
fig.savefig(R/'assets/motion-results.png',dpi=180);plt.close(fig)
df=pd.read_csv(R/'data/lig_resistance.csv');v=df.pivot(index='power_percent',columns='speed_percent',values='resistance_ohm')
fig,ax=plt.subplots(figsize=(7.5,5.5),layout='constrained');im=ax.imshow(v.values,cmap='YlGnBu')
for i in range(5):
    for j in range(5): ax.text(j,i,str(v.iloc[i,j]),ha='center',va='center',color='white' if v.iloc[i,j]>600 else navy,fontweight='bold')
ax.set(xticks=range(5),xticklabels=v.columns,yticks=range(5),yticklabels=v.index,xlabel='Laser speed (% of machine setting)',ylabel='Laser power (% of machine setting)',title='LIG fabrication | Measured resistance')
fig.colorbar(im,ax=ax,label='Resistance (ohm)');fig.savefig(R/'assets/lig-resistance.png',dpi=180);plt.close(fig)
# One observation per power-speed cell: additive two-factor ANOVA without replication.
x=v.to_numpy(float);gm=x.mean();ss_p=x.shape[1]*((x.mean(axis=1)-gm)**2).sum();ss_s=x.shape[0]*((x.mean(axis=0)-gm)**2).sum();ss_e=((x-gm)**2).sum()-ss_p-ss_s
ms_e=ss_e/16
summary={'n_paired_trials':len(m),'mean_predicate_mm':m.predicate_mm.mean(),'mean_prototype_mm':m.prototype_mm.mean(),'descriptive_reduction_percent':100*(1-m.prototype_mm.mean()/m.predicate_mm.mean()),'motion_paired_t_one_sided_recomputed':float(ttest_rel(m.predicate_mm,m.prototype_mm,alternative='greater').pvalue),'fluid_dispersion_paired_t_two_sided':float(ttest_rel(d.predicate_px,d.prototype_px).pvalue),'lig_additive_anova_power_p':float(f.sf(ss_p/4/ms_e,4,16)),'lig_additive_anova_speed_p':float(f.sf(ss_s/4/ms_e,4,16))}
(R/'data/summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
