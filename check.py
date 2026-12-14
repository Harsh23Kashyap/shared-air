"""Independent set-based reference over complete and partial graphs."""
import itertools,json,sys
from pathlib import Path
pairs=list(itertools.combinations(range(5),2));nodes=[frozenset(i for i in range(5) if mask&(1<<i)) for mask in range(32)]
refs={}
for code in range(1024):
 conflicts=[set(pair) for i,pair in enumerate(pairs) if code&(1<<i)]
 feasible=[mask for mask,chosen in enumerate(nodes) if all(not pair<=chosen for pair in conflicts)]
 refs[code]=(max(len(nodes[m]) for m in feasible),set(feasible))
d=json.loads(Path(sys.argv[1]).read_text());assert len(d['records'])==59049;seen=set();completions=0
for known,unknown,optimistic,robust,witness in d['records']:
 assert not known&unknown and (known,unknown) not in seen;seen.add((known,unknown))
 unknown_indices=[i for i in range(10) if unknown&(1<<i)];values=[]
 for flags in itertools.product((0,1),repeat=len(unknown_indices)):
  completion=known+sum((1<<i) for i,b in zip(unknown_indices,flags) if b)
  maximum,feasible=refs[completion];assert robust in feasible;values.append(maximum);completions+=1
 assert min(values)==len(nodes[robust]);assert max(values)==len(nodes[optimistic])
 assert optimistic in refs[known][1] and robust in refs[known|unknown][1]
 for mask,graph in [(optimistic,known),(robust,known|unknown)]:
  candidates=refs[graph][1];expected=min(m for m in candidates if len(nodes[m])==refs[graph][0]);assert mask==expected
 risky=any(set(pair)<=nodes[optimistic] for i,pair in enumerate(pairs) if unknown&(1<<i))
 assert bool(witness)==risky
 if witness:assert witness&unknown and witness.bit_count()==1 and optimistic not in refs[known|witness][1]
assert completions==1048576
print('59049 partial maps;1048576 completions;1024 independently enumerated complete graphs passed.')
