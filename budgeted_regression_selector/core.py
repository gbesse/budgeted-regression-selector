from .common import integer,identifier,unique_ids

def run(data):
    features=data['features'];tests=data['tests'];budget=integer(data['budget_ms'],0,10**12);setups=data.get('setup_costs_ms',{})
    if len(features)>60 or len(tests)>20 or len(setups)>100:raise ValueError('size')
    keys=unique_ids(features);testids=unique_ids(tests);index={k:i for i,k in enumerate(testids)};weights={f['id']:integer(f['weight'],0,10**12) for f in features};changed=data['changed']
    if len(changed)!=len(set(changed)) or not set(changed)<=set(keys):raise ValueError('changed')
    for key,cost in setups.items():identifier(key);integer(cost,0,10**12)
    relevant={k:i for i,k in enumerate(changed)};coverage=[]
    for t in tests:
        integer(t['runtime_ms'],1,10**12)
        if not set(t['covers'])<=set(keys) or type(t.get('mandatory',False)) is not bool or not set(t.get('requires',[]))<=set(testids) or not set(t.get('setups',[]))<=set(setups):raise ValueError('test')
        coverage.append(sum(1<<relevant[k] for k in set(t['covers']) if k in relevant))
    closures={};visiting=set()
    def closure(i):
        if i in visiting:raise ValueError('test_dependency_cycle')
        if i in closures:return closures[i]
        visiting.add(i);mask=1<<i
        for key in tests[i].get('requires',[]):mask |=closure(index[key])
        visiting.remove(i);closures[i]=mask;return mask
    for i in range(len(tests)):closure(i)
    mandatory=0
    for i,t in enumerate(tests):
        if t.get('mandatory'):mandatory |=closures[i]
    state_limit = integer(data.get('state_limit', 2_500_000), 1, 2_500_000)
    measured={}
    def measure(mask):
        if mask in measured:return measured[mask]
        cost=0;covered=0;used=set();ids=[]
        for i,t in enumerate(tests):
            if mask>>i&1:cost+=t['runtime_ms'];covered|=coverage[i];used.update(t.get('setups',[]));ids.append(t['id'])
        cost+=sum(setups[k] for k in used);score=sum(weights[k] for k,i in relevant.items() if covered>>i&1);result=(score,cost,tuple(sorted(ids)),covered,tuple(sorted(used)));measured[mask]=result;return result
    initial=measure(mandatory)
    if initial[1]>budget:return {'feasible':False,'reason':'mandatory_tests_exceed_budget','mandatory_runtime_ms':initial[1],'selected_tests':[]}
    suffix=[0]*(len(tests)+1)
    for i in range(len(tests)-1,-1,-1):suffix[i]=suffix[i+1]|closures[i]
    best=[initial];visited=0; exhausted=False
    def search(i,mask,forbidden):
        nonlocal visited, exhausted
        if visited >= state_limit:
            exhausted = True
            return
        visited+=1;candidate=measure(mask)
        if candidate[1]>budget:return
        if (-candidate[0],candidate[1],candidate[2])<(-best[0][0],best[0][1],best[0][2]):best[0]=candidate
        if i==len(tests) or measure(mask|suffix[i])[0]<best[0][0]:return
        if mask>>i&1:search(i+1,mask,forbidden);return
        if not closures[i]&forbidden:search(i+1,mask|closures[i],forbidden)
        search(i+1,mask,forbidden|1<<i)
    search(0,mandatory,0);score,cost,ids,covered,used=best[0]
    return {'feasible':True,'selected_tests':list(ids),'runtime_ms':cost,'selected_setups':list(used),'setup_runtime_ms':sum(setups[k] for k in used),'covered_weight':score,'uncovered_changed_features':[k for k,i in relevant.items() if not covered>>i&1],'searched_states':visited,'optimality_verified':not exhausted,'scope':'bounded subset optimization with prerequisite closure and shared setup costs; inspect optimality_verified if a state limit was reached'}
