import json,re,html,collections,sys
from urllib.parse import urlparse
R=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'all.json')); G=json.load(open('gsc.json')); q=collections.defaultdict(list)
for x in json.load(open('q.json')): q[x[0]].append(x)
st=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style|svg).*?</\1>','',h,flags=re.S)))).strip()
P={urlparse(r['link']).path for r in R}
def reg(h):
    a=h.find('<h1'); b=h.rfind('<footer'); x=h[a:b if b>a else None]; return re.sub(r'<aside style="position:sticky.*?</aside>','',x,flags=re.S)
def lk(x): return {urlparse(html.unescape(u)).path for u in re.findall(r'href="([^"]+)"',x) if u.startswith('/') or '//advocateakashchikate.com' in u}&P
bt=collections.defaultdict(collections.Counter); n=collections.Counter(r['t'] for r in R)
for r in R:
    r['L']=lk(reg(r['html']))
    for l in r['L']: bt[r['t']][l]+=1
inb=collections.Counter()
for r in R:
    me=urlparse(r['link']).path; r['L']={l for l in r['L'] if l!=me and not (n[r['t']]>10 and bt[r['t']][l]>.6*n[r['t']])}
    for l in r['L']: inb[l]+=1
SKIP=re.compile(r'^/(privacy|disclaimer|bar-council-compliance|thank-you|blog|contact|sitemap)/')
O=[]
for r in R:
    h=r['html']; x=reg(h); t=st(x); p=urlparse(r['link']).path; g=G.get(r['link'],(0,0,0)); m=lambda k:html.unescape((re.search(r'<meta name="%s" content="([^"]*)'%k,h) or [0,''])[1])
    title=html.unescape((re.search(r'<title>(.*?)</title>',h,re.S) or [0,''])[1]); d=m('description'); hs=[st(z) for z in re.findall(r'<h[23][^>]*>(.*?)</h[23]>',x,re.S)]
    ld=re.findall(r'"@type":\s*"([A-Za-z]+)"',h); lv=[int(z) for z in re.findall(r'<h([1-6])[ >]',x)]
    c=dict(F_title=25<=len(title)<=62,F_desc=100<=len(d)<=165,F_kw=bool(r['meta'].get('rank_math_focus_keyword')) or r['t']=='case_result',
      L_in=inb[p]>=3,L_out=len(r['L'])>=3,L_src=bool(re.search(r'href="https?://[^"]*(indiacode|indiankanoon|\.gov\.in|\.nic\.in|sci\.gov|ecourts|barcouncil|bombayhighcourt)',x)),
      O_ans=bool(re.search(r'in short|थोडक्यात|संक्षेप|quick answer|सीधा जवाब|akc-qa|akc-takeaways|एका नजरेत|एक नज़र',x[:6000],re.I)),O_struct=len(hs)>=3,O_q=sum('?' in z for z in hs)>=2,O_fmt=bool(re.search('<table|<ol|<ul',x)),O_schema=any(z in ld for z in('FAQPage','Article','BlogPosting','NewsArticle','LegalService','Attorney','Service')),
      W_cta='tel:' in x and 'wa.me' in x,W_svc=any('/practice-areas/' in l or 'high-court-lawyer' in l or '/criminal-lawyer/' in l for l in lk(x)),W_trust=bool(re.search(r'MAH/4681',x)),W_disc=bool(re.search(r'not (?:legal )?advice|does not constitute|कानूनी सलाह नहीं|कायदेशीर सल्ला नाही',t,re.I)))
    O.append(dict(id=r['id'],t=r['t'],p=p,title=title,desc=d,imp=g[1],clk=g[0],pos=round(g[2],1),inb=inb[p],w=len(t.split()),lv=any(b-a>1 for a,b in zip(lv,lv[1:])),h1=lv.count(1),c=c,s=sum(c.values()),skip=bool(SKIP.match(p))))
json.dump(O,open(sys.argv[2] if len(sys.argv)>2 else 'score2.json','w'),ensure_ascii=False)
A=[o for o in O if not o['skip']]; K=list(O[0]['c'])
print(len(O),'scored; working pages',len(A),'max',len(K),'avg',round(sum(o['s'] for o in A)/len(A),2))
for k in K: f=[o for o in A if not o['c'][k]]; print(k,len(f),collections.Counter(o['t'] for o in f).most_common(),'' if len(f)>14 else [o['p'] for o in f])
if '-q' not in sys.argv:
    print('heading skips',collections.Counter(o['t'] for o in A if o['lv'])); print('h1!=1',[o['p'] for o in A if o['h1']!=1])
    for o in sorted(A,key=lambda o:o['inb'])[:200]:
        if o['inb']<3: print('in',o['inb'],o['t'][:5],o['id'],o['p'],int(o['imp']))
    print('LONGT',[(o['id'],len(o['title']),o['title']) for o in A if not o['c']['F_title']])
    print('DESC',[(o['id'],len(o['desc'])) for o in A if not o['c']['F_desc']])
