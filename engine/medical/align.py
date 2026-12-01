import re, math, json
lines=open('text.txt').read().strip().split('\n')
def syl(s):
    s=s.lower();n=len(re.findall(r'[aeiouyàâéèêëîïôûùœ]+',s))
    n-=len(re.findall(r'[^aeiouyàâéèêëîïôûùœ\s]e(?=[\s,.:;?!]|$)',s))*0.7
    return max(1,n)
# clauses with end-punct
cl=[]
for l in lines:
    for m in re.finditer(r'[^,.:?]+[,.:?]',l):
        t=m.group(0).strip();cl.append((t,syl(t),t[-1] in '.?'))
v=[float(x) for x in open('sil.txt').read().split()]
sil=[(v[i],v[i+1]) for i in range(0,len(v)-1,2)]
segs=[(sil[i][1],sil[i+1][0] if i+1<len(sil) else float(open('dur.txt').read())) for i in range(len(sil))]
segs=[s for s in segs if s[1]-s[0]>0.05]
n=len(segs);m=len(cl);print(n,m)
gap=[segs[i+1][0]-segs[i][1] for i in range(n-1)]+[1]
def cost(rate):
    INF=1e9;dp={(0,0):(0,None)}
    best={}
    best[(0,0)]=(0,None)
    for i in range(n+1):
        for j in range(m+1):
            if (i,j) not in best: continue
            c0=best[(i,j)][0]
            for di in range(1,4):
                for dj in range(1,5):
                    if i+di>n or j+dj>m: continue
                    dur=sum(segs[k][1]-segs[k][0] for k in range(i,i+di))
                    sy=sum(cl[k][1] for k in range(j,j+dj))
                    c=(math.log(sy/(dur*rate)))**2*3
                    c+=0.6*(di-1)+0.6*(dj-1)
                    end=cl[j+dj-1][2];g=gap[i+di-1]
                    if end and g<0.3: c+=1.5
                    if (not end) and g>0.7: c+=0.8
                    key=(i+di,j+dj)
                    if key not in best or best[key][0]>c0+c: best[key]=(c0+c,(i,j))
    return best
res=None
for rate in [4.5,5,5.5,6,6.5,7]:
    b=cost(rate);print(rate,b.get((n,m),(None,))[0])
b=cost(6.0);k=(n,m);groups=[]
while b[k][1] is not None:
    p=b[k][1];groups.append((p,k));k=p
groups.reverse()
out=[]
for (i,j),(i2,j2) in groups:
    a=segs[i][0];e=segs[i2-1][1]
    txt=' '.join(cl[x][0] for x in range(j,j2))
    out.append([round(a,2),round(e,2),txt]);print(round(a,2),round(e,2),'|',txt)
json.dump(out,open('groups.json','w'),ensure_ascii=False)
