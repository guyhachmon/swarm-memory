"""Independent implementation. Run with Python 3 and NumPy.
python check.py             # repeat the 10,000-run check
python check.py rounds.csv  # also check all 240,000 published choices
"""
import csv, json, sys
import numpy as np

def decide(reports, rule):
    scores = reports.sum(axis=2)
    choices = np.ones(scores.shape, dtype=int)
    for t in range(80):
        history = scores[:, :t+1]
        if rule == "permanent":
            tally = history.sum(axis=1)
        elif rule == "fading":
            # Explicit weighted sum, independent of the JavaScript recurrence.
            tally = (history * 0.8**np.arange(t, -1, -1)).sum(axis=1)
        else:
            tally = history[:, -int(rule):].sum(axis=1)
        choices[:, t] = np.where(tally == 0, choices[:, t-1], np.sign(tally))
    return choices

def count(reports, truth, split, rules):
    totals = {}
    for rule in rules:
        wrong = decide(reports, rule) != truth
        totals[rule] = [int(wrong[:, :split].sum()), int(wrong[:, split:].sum())]
    return totals

def published_csv(path):
    with open(path, newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 80000
    assert all((int(r["run"]),int(r["round"])) == (i//80+1,i%80+1) for i,r in enumerate(rows))
    def read(col):
        return np.array([{"A":1,"B":-1}[r[col]] for r in rows]).reshape(1000,80)
    v = np.stack([read("scout"+str(k)) for k in range(1,6)],axis=2)
    y = read("open")
    assert np.all(y == np.where(np.arange(80)<40,1,-1))
    for k,key in [("permanent","permanent"), (8,"last8"), ("fading","fading")]:
        assert np.array_equal(decide(v,k),read(key))
    return dict(firstCorrect=int((v[:,0,0]==1).sum()), errors=count(v,y,40,["permanent",8,"fading",4]))

# All scenarios reuse the same draws so only the environment changes.
draws = np.random.Generator(np.random.PCG64(20261224)).random((10000,80,5))
signs = np.where(draws<.7,1,-1)
out = dict(generator="NumPy PCG64",seed=20261224,runs=10000,firstCorrect=int((signs[:,0,0]==1).sum()),
           units="Wrong choices in first phase and second phase. No switch uses a split at 40.")
for name,flip in [("after40",40),("after10",10),("noSwitch",80)]:
    truth = np.where(np.arange(80)<flip,1,-1)
    out[name] = count(signs*truth[None,:,None],truth,min(40,flip),["permanent",8,"fading",4])
if len(sys.argv)>1:
    out["publishedCSV"] = published_csv(sys.argv[1])
print(json.dumps(out,indent=2))
