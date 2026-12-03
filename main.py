import json,glob,re
F=re.compile(r'[^\W_]+').findall
L=lambda s:[x.lower()for x in F(s)]
N=lambda s:[w for w in F(s)if w!='I'and w[0].isupper()]
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
f=glob.glob('/input/*.in')[0]
n,m,h,g=json.load(open(f)).values()
w={x for x in L(g)if len(x)>2}
u=[t[6:]for t in h if t[:6]=='user: ']
b=[t for t in u if{x.lower()for x in F(t)if len(x)>2}&w]
r=[]
[r.append(x)for t in b for x in N(t)if x not in r]
s=f"{n}, {M[m]}! i'm here with you"
if r:s+=', thinking of '+' and '.join(r)
p=[t[11:]for t in h if t[:11]=='companion: ']
if p and L(s)==L(p[-1]):s+=' again'
e=['mentioned '+x for x in dict.fromkeys(N(g))]
json.dump({'reply':s,'remember':e},open('/output/'+f[7:-3]+'.out','w'))
