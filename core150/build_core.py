# usage: python3 build_core.py <internal index.html> <picks.json> <out index.html>
# 내부용 사이트에서 picks.json에 적은 시험(탭)별 문항만 남겨 조원용 사이트를 만든다.
# picks.json = {"<시험 ID>": {"<묶음>": [문항 ID, ...], ...}, ...}  — 적힌 순서대로 탭이 나온다(왼쪽이 최신).
# 탭 구조·편의기능·해설은 내부 사이트와 같고, 문항 수만 줄어든다.
import json,sys
from collections import Counter
src,pk,dst=sys.argv[1:4]
s=open(src,encoding='utf-8').read()
P=json.load(open(pk,encoding='utf-8'))
# 조원들 풀이 기록이 이어지도록 시험별 저장 키는 바꾸지 않는다
KEYS={'1208':'woori-exam-1208-core150-v1'}
i=s.index('const EXAMS=')+len('const EXAMS=')
obj,end=json.JSONDecoder().raw_decode(s[i:])
out={}
for eid,groups in P.items():
    if eid not in obj: sys.exit('exam not in source: '+eid)
    ex=obj[eid]
    ids=[x for v in groups.values() for x in v]
    assert len(ids)==len(set(ids)),'duplicate pick in '+eid
    by={q['id']:q for q in ex['Q']}
    missing=[x for x in ids if x not in by]
    if missing: sys.exit(eid+': picked ids not in source: '+', '.join(missing))
    keep=set(ids)
    ex['Q']=[q for q in ex['Q'] if q['id'] in keep]   # 원래 교안 순서 유지
    used={q['c'] for q in ex['Q']}
    ex['CH']=[c for c in ex['CH'] if c[0] in used]
    usedS={c[0][0] for c in ex['CH']}
    ex['SUBJ']=[x for x in ex['SUBJ'] if x[0] in ('all','stat') or x[0] in usedS]
    ex['NEW']=[c for c in ex.get('NEW',[]) if c in used]
    for r in ('reset','reset2'):
        if r in ex: ex[r]=[x for x in ex[r] if x in keep]
    tag='<span id="total" hidden></span>'
    ex['sub']=ex['sub'].replace(tag,'')+' · 핵심 %d문항'%len(ex['Q'])+tag
    ex['key']=KEYS.get(eid,'woori-exam-%s-core150-v1'%eid)
    out[eid]=ex
    print('ok',eid,ex['name'],len(ex['Q']),dict(Counter(q['c'] for q in ex['Q'])),dict(Counter(q['t'] for q in ex['Q'])))
js=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','\\u003c/').replace('<','\\u003c')
s=s[:i]+js+s[i+end:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a))
    s=s.replace(a,b)
order=list(P)
import re
m=re.search(r'const EXAM_ORDER=\[[^\]]*\];',s); assert m
s=s[:m.start()]+'const EXAM_ORDER='+json.dumps(order)+';'+s[m.end():]
m=re.search(r'if\(!EXAMS\[EXID\]\)EXID="[^"]*";',s); assert m
s=s[:m.start()]+'if(!EXAMS[EXID])EXID=%s;'%json.dumps(order[0])+s[m.end():]
# 지난 조원용 사이트가 저장해 둔 탭(12/08)에 갇히지 않도록 마지막 탭 기억 키를 따로 쓴다
rep('"woori-exam-cur"','"woori-exam-core-cur"',3)
s=s.replace(',["mock","모의고사 20"]]',']')  # 내부 사이트에서 이미 빠졌으면 그냥 넘어감
rep('<title>우리은행 신입행원 시험 대비</title>','<title>핵심 150 · 우리은행 신입행원</title>')
rep('document.title=EXM.name+" · 우리은행 신입행원";','document.title=EXM.name+" · 핵심 150 · 우리은행 신입행원";')
open(dst,'w',encoding='utf-8').write(s)
