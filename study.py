"""Complete finite authored conflict-map census; no RF measurements."""
import itertools,json,sys
from collections import Counter
from pathlib import Path
EDGES=list(itertools.combinations(range(5),2))
SCHEDULE_EDGES=[sum(1<<i for i,(a,b) in enumerate(EDGES) if mask&(1<<a) and mask&(1<<b)) for mask in range(32)]
def choose(conflicts):
 return min((m for m in range(32) if not SCHEDULE_EDGES[m]&conflicts),key=lambda m:(-m.bit_count(),m))
def analyze():
 hist=Counter();risky=0;records=[]
 for states in itertools.product(range(3),repeat=10):
  known=sum(1<<i for i,s in enumerate(states) if s==1)
  unknown=sum(1<<i for i,s in enumerate(states) if s==2)
  optimistic=choose(known);robust=choose(known|unknown)
  gap=optimistic.bit_count()-robust.bit_count();hist[gap]+=1
  witness=SCHEDULE_EDGES[optimistic]&unknown
  risky+=bool(witness)
  records.append([known,unknown,optimistic,robust,(witness&-witness) if witness else 0])
 return {'model':'Authored five-request pairwise conflict maps','scenario_count':len(records),'gap_histogram':dict(sorted(hist.items())),'optimistic_unknown_pair_cases':risky,'robust_conflict_violations':sum(bool(SCHEDULE_EDGES[r[3]]&(r[0]|r[1])) for r in records),'columns':['known_mask','unknown_mask','optimistic_schedule','robust_schedule','first_unknown_conflict_witness'],'records':records}
if __name__=='__main__':
 p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True);(p/'results.json').write_text(json.dumps(analyze(),separators=(',',':'))+'\n')
