import hashlib,hmac,json
KEY=b'fixture-only'
def sign(d): return hmac.new(KEY,json.dumps(d,sort_keys=True).encode(),hashlib.sha256).hexdigest()
def decide(arm,d,tag,state,seen):
    if d is None or d['status']!='terminal_absent': return False
    if arm>=1 and not hmac.compare_digest(sign(d),tag): return False
    if arm>=2 and (d['request']!='r1' or d['epoch']!=2 or d['nonce'] in seen): return False
    if arm>=3 and state!='terminal_absent': return False
    return True
base=dict(request='r1',epoch=2,nonce='n1',status='terminal_absent')
rows=[]
for name,changes,state,seen,tamper in [('valid',{},'terminal_absent',[],False),('active',{'status':'active'},'active',[],False),('tampered',{},'active',[],True),('stale',{'epoch':1},'active',[],False),('wrong_request',{'request':'r2'},'active',[],False),('signed_false',{},'active',[],False),('replay',{},'active',['n1'],False),('unavailable',None,'unknown',[],False)]:
    d=None if changes is None else base|changes
    tag='' if d is None or tamper else sign(d)
    for arm in range(4):
        rows.append(dict(case=name,arm=arm,expected=name=='valid',allowed=decide(arm,d,tag,state,seen)))
summary=[dict(arm=a,false_accept=sum(r['allowed'] and not r['expected'] for r in rows if r['arm']==a),false_reject=sum(not r['allowed'] and r['expected'] for r in rows if r['arm']==a)) for a in range(4)]
negative=decide(3,base,sign(base),'terminal_absent',[])
assert negative and all(x['false_reject']==0 for x in summary)
print(json.dumps(dict(rows=rows,summary=summary,corrupted_oracle_allows_unsafe_retry=negative),indent=2))
