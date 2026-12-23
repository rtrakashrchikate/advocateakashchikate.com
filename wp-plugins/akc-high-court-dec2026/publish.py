import sys,re,json; sys.path[:0]=['../p18','.']; from fx import api,rep; from pages import U
ids=json.load(open('ids.json'))
for s,i in ids.items():
    c=api(f'/wp-json/wp/v2/pages/{i}?context=edit')['content']['raw']
    c2=re.sub(r'<!-- akc-draft:.*?-->\n?','',c); assert 'akc-draft' not in c2
    r=api(f'/wp-json/wp/v2/pages/{i}',dict(content=c2,status='publish')); print(i,r['status'],r['link'])
rows=[('Illegal act or order of the police or State','criminal-writ-petition','Criminal writ petition: the five writs'),
('Police not registering an FIR, or not acting','writ-of-mandamus-police-directions','Writ of mandamus and directions to the police'),
('Person illegally detained, or a child kept away','habeas-corpus-petition','Habeas corpus petition'),
('Wrong order by a Magistrate or Sessions Court','criminal-revision','Criminal revision'),
('Tadipar notice or order','externment-tadipar-order-challenge','Externment (tadipar) orders'),
('Parole or furlough rejected','parole-furlough-rejected','Parole and furlough')]
c=api('/wp-json/wp/v2/pages/2814?context=edit')['content']['raw']
if U['criminal-revision'] not in c:
    li='\n'.join(f'<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">{a}<br><a href="{U[k]}" style="font-weight:600;">{t}</a></li>' for a,k,t in rows)
    c=rep(c,'\n</ul>\n<!-- /akc-hc-index -->','\n'+li+'\n</ul>\n<!-- /akc-hc-index -->'); print('2814',api('/wp-json/wp/v2/pages/2814',dict(content=c))['status'])
f='../p31/menu_snippet.php'; m=open(f).read()
if U['criminal-revision'] not in m:
    a="				'/mpda-detention-pune-habeas-corpus/'                      => 'MPDA detention and habeas corpus',\n"
    n="				'/mpda-detention-pune-habeas-corpus/'                      => 'MPDA detention',\n"+''.join(f"				'{U[k]}' => '{t}',\n" for k,t in [('criminal-writ-petition','Criminal writ petition'),('writ-of-mandamus-police-directions','Mandamus: directions to police'),('habeas-corpus-petition','Habeas corpus'),('criminal-revision','Criminal revision'),('externment-tadipar-order-challenge','Externment (tadipar)'),('parole-furlough-rejected','Parole and furlough')])
    m=rep(m,a,n); open(f,'w').write(m)
