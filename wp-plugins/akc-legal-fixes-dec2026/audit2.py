import sys,re,json,html,collections; sys.path[:0]=['../p38']
from tx import tx
b=tx('bns.html'); print('similar tags',len(re.findall('Similar to',b)))
H={}
for z in re.finditer(r'(?<![\d.(])(\d{1,3})\. ([A-Z][^.]{3,110})\.',b): H.setdefault(z[1],z[2])
print(len(H))
a=json.load(open('all.json')); n=r'(\d{1,3}[A-Z]{0,2})(?:\([\w]+\))*'; gap=r'[^\d.;|]{0,40}?'
P1=re.compile(n+r'\s*(?:of the\s*)?BNS\b'+gap+n+r'(?=[^\d]{0,10}IPC)',re.I); P2=re.compile(n+r'\s*IPC'+gap+n+r'(?=[^\d]{0,8}BNS\b)',re.I); P3=re.compile(r'\bBNS\s*(?:Section|धारा|कलम)?\s*'+n+r'[^\d.;|]{0,12}IPC\s*'+n,re.I)
C=collections.defaultdict(lambda:collections.defaultdict(list)); X={}
for t,i,l,ti,c,m in a:
    x=' '.join([ti]+list(m.values()))+' . '+re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',lambda z:' | ' if z[0] in('</td>','</th>','</li>','</p>','</h2>','</h3>') else '',c))); X[i]=(l,x)
    for P,o in((P1,0),(P2,1),(P3,0)):
        for z in P.finditer(x):
            nw,ol=(z[1],z[2]) if not o else (z[2],z[1]); C[nw][ol].append((i,x[max(0,z.start()-40):z.end()+30]))
json.dump(X,open('text.json','w'),ensure_ascii=False)
for k in sorted(C,key=lambda s:int(re.sub(r'\D','',s))): print(k,'[',H.get(k,'?')[:60],']',{o:(len(v),sorted({q[0] for q in v})[:4]) for o,v in C[k].items()})
