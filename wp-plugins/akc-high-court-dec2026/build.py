import sys,re,html,json; sys.path[:0]=['../p18','../p26','.']
from fx import api; from common import cta_en; from pages import PAGES,U
import urllib.request,ssl,os,concurrent.futures as cf
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
X=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
norm=lambda s:re.sub(r'[^a-z0-9]+',' ',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).lower()).strip()
def get(d):
    f=f'../hc/{d}.html'
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://indiankanoon.org/doc/{d}/',headers={'User-Agent':UA}),context=X,timeout=50).read())
    return re.sub(r'(?: \d+)+(?= )','',' '+norm(open(f,errors='ignore').read())+' ')
out={}; ids=set(re.findall(r'indiankanoon\.org/doc/(\d+)',json.dumps([P['parts'] for P in PAGES.values()])))
with cf.ThreadPoolExecutor(6) as e: T=dict(zip(ids,e.map(get,ids)))
bad=0
for s,P in PAGES.items():
    body='\n'.join(P['parts']); vis=norm(body)
    for q in re.findall(r'“([^”]{18,})”',body):
        nq=re.sub(r'(?: \d+)+(?= )','',' '+norm(q)+' ').strip()
        hit=[i for i in T if nq in T[i]]; 
        print(s[:12],'QUOTE',hit or '*** NOT FOUND',q[:70]); bad+=not hit
    assert not re.search(r'\b(best|expert|specialist|guarantee)\b',vis),s
    c='<!-- akc-draft: pending review by Adv. Akash R. Chikate; not reviewed yet (23 Dec 2026) -->\n<!-- wp:html -->\n'+P['parts'][0]+'\n'+cta_en(*P['cta'])+'\n'+'\n\n'.join(P['parts'][1:])+'\n<p>For the full list of matters, see <a href="/bombay-high-court-lawyer-pune/">Bombay High Court matters handled from Pune</a>.</p>\n'+cta_en(*P['cta'])+'\n<p><em>Judgments and sections on this page were checked against published texts on 23 December 2026.</em></p>\n<p><em>This page explains the law in general terms and is not legal advice. Every case depends on its own facts.</em></p>\n<!-- /wp:html -->'
    out[s]=c; print(s,len(vis.split()),'words | seo',len(P['seo']),'desc',len(P['desc']))
if '--save' in sys.argv and not bad:
    ids={}
    for s,c in out.items():
        P=PAGES[s]; ex=api(f'/wp-json/wp/v2/pages?slug={s}&status=draft,publish&_fields=id')
        b=dict(title=P['title'],content=c,slug=s,status='draft',parent=2814,meta=dict(rank_math_title=P['seo'],rank_math_description=P['desc'],rank_math_focus_keyword=P['kw']))
        r=api('/wp-json/wp/v2/pages'+(f'/{ex[0]["id"]}' if ex else ''),b); ids[s]=r['id']; print(r['id'],r['status'],s)
    json.dump(ids,open('ids.json','w'))
links=set(re.findall(r'href="(/[^"]+)"',''.join(out.values())))-set(U.values())
def st(u):
    try: r=urllib.request.urlopen(urllib.request.Request('https://advocateakashchikate.com'+u,headers={'User-Agent':UA}),context=X,timeout=40); return u,r.status,r.geturl().endswith(u)
    except Exception as e: return u,str(e),0
with cf.ThreadPoolExecutor(5) as e:
    print([x for x in e.map(st,links) if x[1]!=200 or not x[2]] or f'{len(links)} internal links OK')
