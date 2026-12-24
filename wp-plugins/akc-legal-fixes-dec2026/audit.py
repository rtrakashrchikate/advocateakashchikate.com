import sys,re,json,html,collections; sys.path[:0]=['../p38']
from tx import tx
b=tx('../p25/ik/bnss.html'); M=collections.defaultdict(set)
parts=re.split(r'\[ ?Similar to Section ([^\]]{1,40}?) from Old[^\]]*\]',b)
for k in range(0,len(parts)-1,2):
    ns=re.findall(r'(?<![\d.])(\d{1,3})\. [A-Z]',parts[k]); old=re.findall(r'\d+[A-Z]*',parts[k+1])
    if ns: M[ns[-1]]|=set(old)
E={'35':{'41','41A'},'36':{'41B'},'58':{'57'},'173':{'154'},'187':{'167'},'193':{'173'}}
for k,v in E.items(): M[k]|=v
if __name__=='__main__':
    print('sample',{k:sorted(M[k]) for k in ('35','48','58','94','144','173','175','183','187','193','223','250','262','268','272','359','360','419','430','438','442','478','479','480','482','483','484','528','530') })
    a=json.load(open('all.json')); W=r'(?:Section|Sections|S\.|Sec\.|u/s|धारा|कलम|dhara|kalam)?'
    n=r'(\d{1,3}[A-Z]?)(?:\([\w]+\))*'; gap=r'[^\d.;|]{0,45}?'
    P1=re.compile(n+r'\s*(?:of the\s*)?BNSS'+gap+n+r'(?=[^\d]{0,12}Cr\.?\s?P\.?C)',re.I); P2=re.compile(n+r'\s*(?:of the\s*)?Cr\.?P\.?C\.?'+gap+n+r'(?=[^\d]{0,8}BNSS)',re.I)
    P3=re.compile(r'BNSS\s*'+n+gap+r'Cr\.?P\.?C\.?[^\d]{0,12}'+n,re.I)
    bad=collections.defaultdict(list); tot=0
    for t,i,l,ti,c,m in a:
        x=' '.join([ti]+list(m.values()))+' . '+re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',lambda z:' | ' if z[0] in('</td>','</th>','</li>','</p>','</h2>','</h3>') else '',c)))
        for P,o in((P1,0),(P2,1),(P3,0)):
            for z in P.finditer(x):
                new,old=(z[1],z[2]) if o==0 else (z[2],z[1]); tot+=1
                if old.upper() not in M.get(new,set()) : bad[(new,old)].append((i,x[max(0,z.start()-70):z.end()+50]))
        for z in re.finditer(r'(\d{3})(?:\(\w+\))*\s*BNSS',x):
            if int(z[1])>531: print('RANGE',i,z[0],x[max(0,z.start()-60):z.end()+40])
        for z in re.finditer(r'(\d{3})(?:\(\w+\))*\s*BNS\b',x):
            if int(z[1])>358: print('RANGE BNS',i,z[0],x[max(0,z.start()-60):z.end()+40])
    print('pairs',tot,'mismatch',len(bad))
    for (n_,o_),v in sorted(bad.items(),key=lambda z:int(re.sub(r'\D','',z[0][0]))): print(f'\n{n_} BNSS ~ {o_} CrPC | act says {sorted(M.get(n_,[]))} | {len(v)}x', *[f'\n   {i}: {s}' for i,s in v[:2]])
