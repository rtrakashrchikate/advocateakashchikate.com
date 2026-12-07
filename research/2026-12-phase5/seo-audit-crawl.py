import re, json, ssl, time, urllib.request, html
from concurrent.futures import ThreadPoolExecutor
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
S='https://advocateakashchikate.com'
def get(u):
    t=time.time(); r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),context=CTX,timeout=60)
    b=r.read().decode('utf8','ignore'); return r.status, r.geturl(), b, time.time()-t
urls=[]
for sm in ['post','page','case_result','practice_area','location_page']:
    _,_,b,_=get(f'{S}/{sm}-sitemap.xml'); urls+= [(sm,u) for u in re.findall(r'<loc>([^<]+)</loc>',b) if not u.endswith(('.jpg','.png','.webp'))]
def one(x):
    sm,u=x
    try: st,fu,b,dt=get(u)
    except Exception as e: return {'url':u,'sm':sm,'err':str(e)[:80]}
    head=b.split('</head>')[0]
    def m(p,s=head):
        r=re.search(p,s,re.S|re.I); return html.unescape(r.group(1).strip()) if r else None
    body=b.split('<body',1)[-1]
    main=re.sub(r'<(script|style|nav|header|footer)[^>]*>.*?</\1>',' ',body,flags=re.S|re.I)
    text=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',main))
    h1=[re.sub(r'<[^>]+>','',h).strip() for h in re.findall(r'<h1[^>]*>(.*?)</h1>',body,re.S|re.I)]
    links=re.findall(r'<a\s[^>]*href="([^"#]+)"[^>]*>',body)
    nofol=re.findall(r'<a\s[^>]*href="(?:https://advocateakashchikate\.com)?/[^"]*"[^>]*rel="[^"]*nofollow',body)
    imgs=re.findall(r'<img\s[^>]*>',body)
    noalt=[i for i in imgs if not re.search(r'\balt="[^"]+"',i)]
    types=sorted(set(re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"',b)))
    return {'url':u,'sm':sm,'status':st,'final':fu,'secs':round(dt,2),'title':m(r'<title>(.*?)</title>'),
      'desc':m(r'<meta name="description" content="([^"]*)"'),'robots':m(r'<meta name="robots" content="([^"]*)"'),
      'canon':m(r'<link rel="canonical" href="([^"]*)"'),'lang':m(r'<html[^>]*lang="([^"]+)"',b[:500]),
      'hreflang':len(re.findall(r'hreflang=',head)),'h1':h1,'words':len(text.split()),
      'int_links':sum(1 for l in links if l.startswith('/') or 'advocateakashchikate.com' in l),'int_nofollow':len(nofol),
      'imgs':len(imgs),'img_noalt':len(noalt),'schema':types,'bytes':len(b),
      'hrefs':[l.split('advocateakashchikate.com')[-1] for l in links if l.startswith('/') or 'advocateakashchikate.com/' in l]}
with ThreadPoolExecutor(8) as ex: res=list(ex.map(one,urls))
json.dump(res,open('crawl.json','w'))
print(len(res),'urls; errors',sum(1 for r in res if 'err' in r))
