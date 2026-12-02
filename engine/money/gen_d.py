import json,re
exec(open('align.py').read().split('# clauses')[0].split('lines=')[0])
def syl(s):
    s=s.lower();n=len(re.findall(r'[aeiouyàâéèêëîïôûùœ]+',s))
    n-=len(re.findall(r'[^aeiouyàâéèêëîïôûùœ\s]e(?=[\s,.:;?!]|$)',s))*0.7
    return max(1,n)
g=json.load(open('groups.json'));out=['/* ---------- sous-titres ---------- */']
for a,e,t in g:
    t=t.replace("'","’").replace(' ?','?').replace(' :',' :')
    w=t.split();ch=[];cur=''
    for x in w:
        if cur and (len(cur)+1+len(x)>15 or cur[-1] in '.?!:'): ch.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: ch.append(cur)
    parts=[[c.replace('?',' ?') if c.endswith('?') else c,round(syl(c),1)] for c in ch]
    out.append('D(%s,%s,%s);'%(a,e,json.dumps(parts,ensure_ascii=False)))
open('d.part','w').write('\n'.join(out)+'\n')
print('\n'.join(out[:6]))
