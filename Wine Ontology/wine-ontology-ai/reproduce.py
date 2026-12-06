import os, json, sys, importlib.metadata as md
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
base=Path(__file__).resolve().parent; os.chdir(base)
nb=json.load(open(base/'wine_ontology_project.ipynb'))
ns={}
for i in [2,3,5,9,11,13,15]:
    code=''.join(nb['cells'][i]['source'])
    if i==2: code=code.replace('FORCE_DEMO = False','FORCE_DEMO = True')
    exec(compile(code, f'cell_{i}', 'exec'), ns)
versions={p:md.version(p) for p in ['rdflib','numpy','pandas','networkx','matplotlib']}
versions['python']=sys.version.split()[0]
print('VERSIONS',versions)
(base/'environment.json').write_text(json.dumps(versions,indent=2))
# verify against original recorded results, within numerical tolerance
import pandas as pd, numpy as np
old=pd.read_csv(base/'expected_evaluation_summary.csv')
new=pd.read_csv(base/'wine_project_outputs/evaluation_summary.csv')
pd.testing.assert_frame_equal(old,new,check_exact=False,rtol=1e-10,atol=1e-12)
print('Original aggregate scores reproduced.')
# Sweep lambda over the original seeded query sequence without changing other parameters.
rng=np.random.default_rng(42); records=[]
for count in [1,2,3,4]:
    for noisy in [False,True]:
        for target,row in ns['catalog'].iterrows():
            for repeat in range(5):
                observed=rng.choice(ns['features'],size=count,replace=False)
                q={f:row[f] for f in observed}
                if noisy:
                    f=rng.choice(observed); alternatives=[x for x in ns['DOMAINS'][f] if x!=q[f]]
                    if f!='color': alternatives=[x for x in alternatives if ns['distance'](f,x,q[f])==1]
                    q[f]=rng.choice(alternatives)
                if not noisy: continue
                sc=ns['scores'](q)
                for lam in [0.,.25,.5,.75,1.]:
                    s=lam*sc['fuzzy']+(1-lam)*sc['bayesian']/sc['bayesian'].max()
                    records.append({'observed':count,'lambda':lam,'hit1':ns['expected_hit'](s,target,1),'hit3':ns['expected_hit'](s,target,3)})
sweep=pd.DataFrame(records).groupby(['lambda'],as_index=False)[['hit1','hit3']].mean()
sweep.to_csv(base/'sensitivity.csv',index=False)
print(sweep.to_string(index=False))
