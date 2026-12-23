import sys,re,os; sys.path[:0]=['../p18','.']; from fx import api; from pages import U
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-menu-23dec'
E='externment-tadipar-order-challenge';W='criminal-writ-petition'
L={('posts',3051):('Ordered to leave the district instead of being detained? See ',E,'externment (tadipar) orders'),
('posts',3070):('Police not registering your FIR? See ','writ-of-mandamus-police-directions','writ of mandamus and directions to the police'),
('posts',2600):('Discharge refused? See ','criminal-revision','criminal revision under BNSS'),
('posts',3068):('For a convicted prisoner, see ','parole-furlough-rejected','the difference between parole and furlough'),
('posts',3069):('To compare the remedies, see ',W,'criminal writ petition, revision or quashing'),
('posts',2712):('If a child is being kept away unlawfully, see ','habeas-corpus-petition','habeas corpus petition')}
for (t,i),(a,k,b) in L.items():
    c=api(f'/wp-json/wp/v2/{t}/{i}?context=edit')['content']['raw']
    if U[k] in c: print(i,'has link'); continue
    m=re.search(r'(<!-- wp:heading[^>]*-->\s*)?<h2[^>]*>[^<]*(?:Frequently|FAQ|Common questions|Questions)[^<]*</h2>',c,re.I)
    if not m: print(i,'NO FAQ HEADING',re.findall(r'<h2[^>]*>(.*?)</h2>',c)[-3:]); continue
    open(f'{B}/{i}.html','w').write(c)
    blk=f'<p>{a}<a href="{U[k]}">{b}</a>.</p>'
    if m[1]: blk=f'<!-- wp:paragraph -->\n{blk}\n<!-- /wp:paragraph -->'
    r=api(f'/wp-json/wp/v2/{t}/{i}',dict(content=c[:m.start()]+blk+'\n\n'+c[m.start():])); print(i,r['status'],'linked')
