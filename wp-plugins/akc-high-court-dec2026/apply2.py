import sys,re,os; sys.path[:0]=['../p18','.']; from fx import api,rep; from sec2 import NDPS,MCOCA
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-sections-23dec'
def get(t,i):
    c=api(f'/wp-json/wp/v2/{t}/{i}?context=edit')['content']['raw']; f=f'{B}/{i}-ndps-mcoca.html'
    if not os.path.exists(f): open(f,'w').write(c)
    return c
def put(t,i,c): print(i,api(f'/wp-json/wp/v2/{t}/{i}',dict(content=c))['status'])
strip=lambda c:re.sub(r'<!-- akc-hc-section -->.*?<!-- /akc-hc-section -->\n*','',c,flags=re.S)
def before(c,h,s):
    m=re.search(r'(<!-- wp:heading[^>]*-->\s*)?<h2[^>]*>'+h+'</h2>',c); assert m
    b=c[:m.start()]; inside=b.count('<!-- wp:html -->')>b.count('<!-- /wp:html -->')
    return b+(s if inside else '<!-- wp:html -->\n'+s+'\n<!-- /wp:html -->')+'\n\n'+c[m.start():]
N='/ndps-act-bail-pune/#high-court'; M='/mcoca-charges-bail-defence-maharashtra/#high-court'
c=strip(get('posts',2590)); c=before(c,'Frequently asked questions',NDPS)
if 'href="#high-court"' not in c: c=rep(c,'There is no Pune bench of the High Court. See <a href="/bail-rejected-sessions-court-pune-what-next/">','There is no Pune bench of the High Court. See <a href="#high-court">NDPS bail in the Bombay High Court</a> and <a href="/bail-rejected-sessions-court-pune-what-next/">')
put('posts',2590,c)
c=strip(get('posts',2595)); c=before(c,'Frequently Asked Questions',MCOCA)
if 'href="#high-court"' not in c: c=rep(c,'MCOCA bail is extremely difficult but not impossible.','MCOCA bail is extremely difficult but not impossible. For recent orders, see <a href="#high-court">MCOCA bail in the Bombay High Court</a>.')
put('posts',2595,c)
for i,u,t in ((2569,N,'NDPS bail in the Bombay High Court'),(2574,M,'MCOCA bail in the Bombay High Court')):
    c=get('practice_area',i)
    if u not in c:
        a=[m for m in re.finditer(r'<h2[^>]*>.*?</h2>',c)][2]; c=c[:a.start()]+f'<p>Bail refused by the Special Court? See <a href="{u}">{t}</a>.</p>\n\n'+c[a.start():]; put('practice_area',i,c)
c=get('pages',2814)
if M not in c:
    c=rep(c,'NDPS case<br><a href="/ndps-act-bail-pune/" style="font-weight:600;">NDPS bail</a>',f'NDPS case: bail refused by the Special Court<br><a href="{N}" style="font-weight:600;">NDPS bail in the High Court</a></li>\n<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">MCOCA case: bail refused by the Special Court<br><a href="{M}" style="font-weight:600;">MCOCA bail in the High Court</a>')
    put('pages',2814,c)
c=get('pages',3558)
if '5287349' not in c:
    c=rep(c,'(Article 22(2) of the Constitution and Section 58 BNSS).','(Article 22(2) of the Constitution and Section 58 BNSS). The time runs from when the person’s liberty was actually curtailed, not from the time in the arrest memo: <a href="https://indiankanoon.org/doc/5287349/" target="_blank" rel="noopener"><em>Sujit Das v. Union of India</em></a> (Supreme Court, 5 November 2026).'); put('pages',3558,c)
f='../p31/menu_snippet.php'; m=open(f).read()
if M not in m:
    a="'SC/ST Act: appeal for ABA',\n"; m=rep(m,a,a+f"\t\t\t\t'{N}' => 'NDPS bail',\n\t\t\t\t'{M}' => 'MCOCA bail',\n"); open(f,'w').write(m)
