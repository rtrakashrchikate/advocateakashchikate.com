import sys,re,os,html; sys.path[:0]=['../p18','../p34','.']; from fx import api,rep; from sec3 import POCSO; from rd import body
n=lambda s:re.sub(r'[^a-z0-9]+',' ',html.unescape(re.sub(r'<[^>]+>','',s)).lower()).strip()
assert n('make detention until conclusion of trial inevitable') in n(body(80923602)); print(len(n(POCSO).split()),'words')
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-sections-23dec'
def get(t,i):
    c=api(f'/wp-json/wp/v2/{t}/{i}?context=edit')['content']['raw']; f=f'{B}/{i}-pocso.html'
    if not os.path.exists(f): open(f,'w').write(c)
    return c
def put(t,i,c): print(i,api(f'/wp-json/wp/v2/{t}/{i}',dict(content=c))['status'])
P='/pocso-act-cases-pune-accused-families/#high-court'
c=get('posts',2602); c=re.sub(r'<!-- wp:html -->\n<!-- akc-hc-section -->.*?<!-- /akc-hc-section -->\n<!-- /wp:html -->\n*','',c,flags=re.S)
a='<!-- wp:heading -->\n<h2>Frequently Asked Questions</h2>'; c=rep(c,a,'<!-- wp:html -->\n'+POCSO+'\n<!-- /wp:html -->\n\n'+a)
if 'href="#high-court"' not in c: c=rep(c,'The Bombay High Court grants bail in appropriate cases — particularly where:','The Bombay High Court grants bail in appropriate cases (see <a href="#high-court">recent orders</a>), particularly where:')
put('posts',2602,c)
c=get('practice_area',2570)
if P not in c: a='<h2>The Special POCSO Court Process in Pune</h2>'; put('practice_area',2570,rep(c,a,f'<p>Bail refused by the Special Court? See <a href="{P}">POCSO bail in the Bombay High Court</a>.</p>\n\n'+a))
c=get('posts',3084)
if P not in c: a='These are the points courts decide on, not grounds that succeed. See '; put('posts',3084,rep(c,a,a+f'<a href="{P}">POCSO bail in the Bombay High Court</a>, '))
c=get('pages',2814)
if P not in c:
    a='style="font-weight:600;">MCOCA bail in the High Court</a></li>'; put('pages',2814,rep(c,a,a+f'\n<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">POCSO case: bail refused by the Special Court<br><a href="{P}" style="font-weight:600;">POCSO bail in the High Court</a></li>'))
f='../p31/menu_snippet.php'; m=open(f).read()
if P not in m: a="=> 'MCOCA bail',\n"; m=rep(m,a,a+f"\t\t\t\t'{P}' => 'POCSO bail',\n"); open(f,'w').write(m)
