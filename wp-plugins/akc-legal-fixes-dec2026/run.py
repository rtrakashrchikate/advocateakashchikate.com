import json,re,sys,os; sys.path[:0]=['../p18','.']
from fx import api; from fixes import F
A={x[1]:x for x in json.load(open('all.json'))}
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/legal-fixes-24dec'; os.makedirs(B,exist_ok=True)
def one(c,f):
    if f[0]=='RE':
        n=len(re.findall(f[1],c,re.S)); return (re.sub(f[1],lambda m:f[2],c,flags=re.S) if n==1 else c),n
    o,w=f[0],f[1]
    for v in (o,o.replace("'",'’'),o.replace("'",'&#8217;'),o.replace('—','&#8212;'),o.replace('—','&#8212;').replace("'",'&#8217;'),o.replace('—','&#8212;').replace('–','&#8211;'),o.replace('–','&#8211;'),o.replace('–','&ndash;').replace('—','&mdash;'),o.replace('₹','&#8377;'),o.replace('₹','&#8377;').replace('–','&#8211;'),o.replace('&','&amp;')):
        n=c.count(v)
        if n==1 or (n and len(f)>2): return c.replace(v,w),1
        if n>1: return c,n
    return c,0
if __name__=='__main__':
    go='go' in sys.argv; bad=0
    for i,fs in F.items():
        t=A[i][0]; c0=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); c=c0['content']['raw']; assert c==A[i][4] or go,i
        n0=c
        for f in fs:
            c,n=one(c,f)
            if n!=1: bad+=1; k=(f[1] if f[0]=='RE' else f[0]); print('MISS',i,n,k[:90])
        if go:
            p=f'{B}/{i}.json'
            if not os.path.exists(p): json.dump({'type':t,'content':n0,'meta':A[i][5]},open(p,'w'),ensure_ascii=False,indent=1)
            print(i,api(f'/wp-json/wp/v2/{t}/{i}',{'content':c})['status'])
    print('misses',bad)
