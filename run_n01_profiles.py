"""Offline N01 replication: fixed held-out Mirai feature rows, four conditions."""
import argparse, hashlib, json, sys, time, platform
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = argparse.ArgumentParser()
p.add_argument('--data', type=Path, default=Path('KitNET-py/mirai3.csv'))
p.add_argument('--kitnet', type=Path, default=Path('KitNET-py'))
p.add_argument('--out', type=Path, default=Path('outputs/verified_profiles'))
a = p.parse_args()
sys.path.insert(0, str(a.kitnet.resolve()))
from KitNET import KitNET
if a.out.exists():
    raise SystemExit(f'Output folder already exists: {a.out}. Choose a new --out to preserve evidence.')
X = pd.read_csv(a.data, header=None).to_numpy(dtype=float)
if X.shape != (100000,115) or not np.isfinite(X).all():
    raise SystemExit(f'Expected finite 100000 x 115 data; got {X.shape}')
a.out.mkdir(parents=True)
splits = {'mapping':[0,5001], 'training':[5001,55001], 'validation':[55001,60000], 'benign_eval':[60000,70000], 'excluded':[70000,75000], 'replacement_source':[75000,85000], 'post_eval':[85000,100000]}
seed=7
rng=np.random.default_rng(seed)
positions=rng.choice(50000,5000,replace=False)
sources=rng.choice(np.arange(75000,85000),5000,replace=False)
protocol={'splits_zero_based_end_exclusive':splits,'dataset_sha256':hashlib.sha256(a.data.read_bytes()).hexdigest(),'seed':seed,'rng':'numpy.default_rng','python':platform.python_version(),'threshold':'95th percentile of each model validation scores','max_autoencoder_size':10,'packet_labels_available':False,'note':'New replication; exact original comparison indices unavailable.'}
(a.out/'comparison_protocol.json').write_text(json.dumps(protocol,indent=2))
results=[]
for pct in (0,1,5,10):
    start=time.time(); n=50000*pct//100
    print(f'\nTraining {pct}% condition ({n} replacements)',flush=True)
    train=X[5001:55001].copy(); train[positions[:n]]=X[sources[:n]]
    pd.DataFrame({'training_position':positions[:n],'original_row':positions[:n]+5001,'replacement_row':sources[:n]}).to_csv(a.out/f'replacement_indices_{pct}pct.csv',index=False)
    model=KitNET(115,10,5000,50000)
    for row in X[:5001]: model.train(row)
    for i,row in enumerate(train):
        model.train(row)
        if (i+1)%10000==0: print(f'  {i+1}/50000 trained',flush=True)
    def score(lo,hi):
        return np.array([model.execute(row) for row in X[lo:hi]])
    val=score(55001,60000); benign=score(60000,70000); post=score(85000,100000)
    scores=np.r_[benign,post]; labels=np.r_[np.zeros(len(benign),dtype=int),np.ones(len(post),dtype=int)]
    if not np.isfinite(np.r_[val,scores]).all(): raise RuntimeError('Nonfinite scores')
    threshold=float(np.quantile(val,.95)); alerts=scores>threshold
    pd.DataFrame({'row':np.arange(55001,60000),'RMSE':val}).to_csv(a.out/f'validation_scores_{pct}pct.csv',index=False)
    pd.DataFrame({'row':np.r_[np.arange(60000,70000),np.arange(85000,100000)],'period_label':labels,'RMSE':scores,'alert':alerts}).to_csv(a.out/f'heldout_scores_{pct}pct.csv',index=False)
    result={'contamination_pct':pct,'replacement_count':n,'roc_auc':roc_auc_score(labels,scores),'threshold':threshold,'benign_alert_pct':100*alerts[:len(benign)].mean(),'post_alert_pct':100*alerts[len(benign):].mean(),'seconds':time.time()-start}
    results.append(result); print(result,flush=True)
    pd.DataFrame(results).to_csv(a.out/'condition_comparison.csv',index=False)
df=pd.DataFrame(results)
fig,ax=plt.subplots(); ax.plot(df.contamination_pct,df.post_alert_pct,'o-',label='Post-activation'); ax.plot(df.contamination_pct,df.benign_alert_pct,'o-',label='Benign'); ax.set(xlabel='Training contamination (%)',ylabel='Alert rate (%)',xticks=[0,1,5,10]); ax.legend(); fig.tight_layout(); fig.savefig(a.out/'condition_comparison.png',dpi=200); plt.close(fig)
print(f'Finished. Evidence: {a.out.resolve()}',flush=True)
