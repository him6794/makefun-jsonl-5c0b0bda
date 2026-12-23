import json, os
I=os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
def bad(c): return c
def check(line, seen):
    try:
        v=json.loads(line, parse_constant=lambda x: (_ for _ in ()).throw(ValueError()))
    except Exception:
        return ('error','bad_json')
    if not isinstance(v, dict) or set(v)!= {'id','kind','amount','tags'}:
        return ('error','bad_record')
    id_=v['id']
    if not isinstance(id_, str) or not (1<=len(id_)<=32) or not all(('A'<=ch<='Z' or 'a'<=ch<='z' or '0'<=ch<='9') for ch in id_):
        return ('error','bad_id')
    if v['kind'] not in ('add','remove','update'):
        return ('error','bad_kind')
    a=v['amount']
    if isinstance(a, bool) or not isinstance(a, (int,float)):
        return ('error','bad_amount')
    if isinstance(a, float) and not a.is_integer():
        return ('error','bad_amount')
    ai=int(a)
    if not (0<=ai<=1000000):
        return ('error','bad_amount')
    t=v['tags']
    if not isinstance(t, list) or len(t)>8 or any(not isinstance(x,str) or not (1<=len(x)<=16) or any(ord(ch)>127 for ch in x) for x in t):
        return ('error','bad_tags')
    if id_ in seen:
        return ('error','duplicate_id')
    seen.add(id_)
    return ('ok', id_, v['kind'], ai, sorted(set(t)))
os.makedirs(O, exist_ok=True)
for f in sorted(os.listdir(I)):
    if not f.endswith('.in'): continue
    data=open(I+'/'+f, encoding='utf-8').read()
    parts=data.split('\n')
    if parts and parts[-1]=='' : parts.pop()
    seen=set(); out=[]
    for n, line in enumerate(parts, 1):
        r=check(line, seen)
        if r[0]=='error':
            out.append(json.dumps({'line':n,'status':'error','code':r[1]}, separators=(',',':'), ensure_ascii=False))
        else:
            out.append(json.dumps({'line':n,'id':r[1],'kind':r[2],'amount':r[3],'tags':r[4],'status':'ok'}, separators=(',',':'), ensure_ascii=False))
    open(O+'/'+f[:-3]+'.out','w',encoding='utf-8').write('\n'.join(out)+'\n')
