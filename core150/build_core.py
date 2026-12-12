# usage: python3 build_core.py <internal index.html> <picks.json> <out index.html>
# 내부용 사이트의 12/08 탭에서 picks.json에 적은 문항만 남겨 조원용 사이트를 만든다.
import json,sys
src,pk,dst=sys.argv[1:4]
s=open(src,encoding='utf-8').read()
P=json.load(open(pk,encoding='utf-8'))
ids=[i for v in P.values() for i in v]
assert len(ids)==len(set(ids)),'duplicate pick'
i=s.index('const EXAMS=')+len('const EXAMS=')
obj,end=json.JSONDecoder().raw_decode(s[i:])
ex=obj['1208']
by={q['id']:q for q in ex['Q']}
missing=[x for x in ids if x not in by]
if missing: sys.exit('picked ids not in source: '+', '.join(missing))
keep=set(ids)
ex['Q']=[q for q in ex['Q'] if q['id'] in keep]   # 원래 교안 순서 유지
used={q['c'] for q in ex['Q']}
ex['CH']=[c for c in ex['CH'] if c[0] in used]
ex['NEW']=[]
ex['reset']=[r for r in ex.get('reset',[]) if r in keep]
if 'reset2' in ex: ex['reset2']=[r for r in ex['reset2'] if r in keep]
ex['name']='12/08 쪽지시험 2차 · 핵심 150'
ex['sub']='<span id="total" hidden></span>'
ex['key']='woori-exam-1208-core150-v1'
js=json.dumps({'1208':ex},ensure_ascii=False,separators=(',',':')).replace('</','\\u003c/').replace('<','\\u003c')
s=s[:i]+js+s[i+end:]
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep('const EXAM_ORDER=["1217","q3","1208","1203"];','const EXAM_ORDER=["1208"];')
rep('<nav class="exams" id="exams" aria-label="시험"></nav>','<nav class="exams" id="exams" aria-label="시험" hidden style="display:none"></nav>')
rep('<p class="sub" id="sub"></p>','<p class="sub" id="sub" hidden style="display:none"></p>')
s=s.replace(',["mock","모의고사 20"]]',']')  # 내부 사이트에서 이미 빠졌으면 그냥 넘어감
rep('<title>우리은행 신입행원 시험 대비</title>','<title>12/08 핵심 150 · 우리은행 신입행원</title>')
rep('document.title=EXM.name+" 대비 · 우리은행 신입행원";','document.title="12/08 핵심 150문제 · 우리은행 신입행원";')
open(dst,'w',encoding='utf-8').write(s)
from collections import Counter
print('ok',len(ex['Q']),dict(Counter(q['c'] for q in ex['Q'])),dict(Counter(q['t'] for q in ex['Q'])))
