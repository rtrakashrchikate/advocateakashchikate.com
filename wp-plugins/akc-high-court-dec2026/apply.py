import sys,re,os; sys.path[:0]=['../p18','.','../p32']; from fx import api,rep; from sections import ABA,SCST; from pages import U
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-sections-23dec'; os.makedirs(B,exist_ok=True)
def get(t,i):
    c=api(f'/wp-json/wp/v2/{t}/{i}?context=edit')['content']['raw']; f=f'{B}/{i}.html'
    if not os.path.exists(f): open(f,'w').write(c)
    return c
def put(t,i,c): print(i,api(f'/wp-json/wp/v2/{t}/{i}',dict(content=c))['status'])
strip=lambda c:re.sub(r'<!-- akc-hc-section -->.*?<!-- /akc-hc-section -->\n*','',c,flags=re.S)
c=strip(get('practice_area',2565)); a='<h2>Anticipatory bail in Hindi and Marathi</h2>'
c=rep(c,a,ABA+'\n\n'+a)
if '#high-court"' not in c: c=rep(c,'or where the case calls for it. See <a href="/bombay-high-court-lawyer-pune/">Bombay High Court criminal lawyer</a>.','or where the case calls for it. See <a href="#high-court">ABA in the Bombay High Court</a>.')
put('practice_area',2565,c)
c=strip(get('practice_area',2575)); a='<!-- akc-new-guides -->'; c=rep(c,a,SCST+'\n\n'+a)
if 'href="#high-court-appeal"' not in c: c=rep(c,'Regular bail after arrest, discharge and quashing remain available.</p>','Regular bail after arrest, discharge and quashing remain available. If the Special Court refuses, see <a href="#high-court-appeal">the appeal to the Bombay High Court</a>.</p>')
put('practice_area',2575,c)
c=get('posts',2816); m=re.search(r'<li>(?:(?!</li>).)*vest bail jurisdiction exclusively in the High Court.*?</li>',c,re.S)
if m: print('OLD:',m[0]); put('posts',2816,c.replace(m[0],'<li>Cases under special Acts follow their own route. NDPS, PMLA and SC/ST Act cases normally start in the Special Court, not in the High Court. In an SC/ST Act case, a refusal is challenged by an <a href="/practice-areas/sc-st-atrocities-act-defence/#high-court-appeal">appeal under Section 14A</a>.</li>'))
# main page: grouped list
AB='/practice-areas/anticipatory-bail/#high-court'; SA='/practice-areas/sc-st-atrocities-act-defence/#high-court-appeal'
G=[('Bail and protection from arrest',[('Fear of arrest, or ABA refused by the Sessions Court',AB,'Anticipatory bail (ABA) in the High Court'),('SC/ST Act case: anticipatory bail refused',SA,'Section 14A appeal to the High Court'),('Bail refused after arrest','/bail-rejected-sessions-court-pune-what-next/','Regular bail in the High Court'),('NDPS case','/ndps-act-bail-pune/','NDPS bail'),('Fraud, bank or company case','/economic-offences-bail-bombay-high-court/','Bail in economic offences'),('Bail wrongly granted to the accused','/cancellation-of-bail-section-483-bnss/','Cancellation of bail')]),
('Ending the case or correcting an order',[('False FIR, or parties have settled','/practice-areas/fir-quashing/','FIR quashing'),('Wrong order by a Magistrate or Sessions Court',U['criminal-revision'],'Criminal revision')]),
('After conviction',[('Conviction by the Sessions Court','/practice-areas/criminal-appeals-suspension-of-sentence/','Appeal and suspension of sentence'),('Parole or furlough rejected',U['parole-furlough-rejected'],'Parole and furlough')]),
('Writs against the police or the State',[('Illegal act or order of the police or State',U['criminal-writ-petition'],'Criminal writ petition: the five writs'),('Police not registering an FIR, or not acting',U['writ-of-mandamus-police-directions'],'Writ of mandamus and directions to the police'),('Person illegally detained, or a child kept away',U['habeas-corpus-petition'],'Habeas corpus petition'),('Preventive detention order','/mpda-detention-pune-habeas-corpus/','MPDA detention'),('Tadipar notice or order',U['externment-tadipar-order-challenge'],'Externment (tadipar) orders'),('Stopped at the airport, or passport issue','/look-out-circular-loc-travel-abroad-pending-case-pune/','Look-out circular')])]
h='<!-- akc-hc-index -->\n<h2>Bombay High Court matters: find your page</h2>\n'+'\n'.join(f'<h3>{g}</h3>\n<ul style="list-style:none;margin:0 0 24px;padding:0;border-top:2px solid #C9A227;">\n'+'\n'.join(f'<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">{a}<br><a href="{u}" style="font-weight:600;">{t}</a></li>' for a,u,t in L)+'\n</ul>' for g,L in G)+'\n<!-- /akc-hc-index -->'
c=get('pages',2814); c,n=re.subn(r'<!-- akc-hc-index -->.*?<!-- /akc-hc-index -->',lambda m:h,c,flags=re.S); assert n==1
if '14A' not in c.split('/akc-hc-index')[1]: c=rep(c,'but a new application to a higher court. See ','but a new application to a higher court. In an SC/ST Act case the remedy is <a href="'+SA+'">an appeal under Section 14A</a>. See <a href="'+AB+'">ABA in the Bombay High Court</a>, ')
put('pages',2814,c)
# menu
f='../p31/menu_snippet.php'; m=open(f).read()
i=m.index("\t\t\t'Bombay High Court' => array("); j=m.index("\t\t\t'Criminal cases' => array(",i)
R=lambda u,t:f"\t\t\t\t'{u}' => '{t}',\n"; H=lambda k,t:f"\t\t\t\t'h:{k}' => '{t}',\n"
new="\t\t\t'Bombay High Court' => array(\n"+R('/bombay-high-court-lawyer-pune/','All High Court matters')+H(1,'Bail')+R(AB,'Anticipatory bail (ABA)')+R(SA,'SC/ST Act: appeal for ABA')+R('/bail-rejected-sessions-court-pune-what-next/','Bail refused by Sessions Court')+R('/cancellation-of-bail-section-483-bnss/','Cancellation of bail')+H(2,'Quashing and revision')+R('/practice-areas/fir-quashing/','FIR quashing')+R(U['criminal-revision'],'Criminal revision')+H(3,'After conviction')+R('/practice-areas/criminal-appeals-suspension-of-sentence/','Appeal and suspension of sentence')+R(U['parole-furlough-rejected'],'Parole and furlough')+H(4,'Writ petitions')+R(U['criminal-writ-petition'],'Criminal writ: the five writs')+R(U['habeas-corpus-petition'],'Habeas corpus')+R(U['writ-of-mandamus-police-directions'],'Mandamus: directions to police')+R('/mpda-detention-pune-habeas-corpus/','MPDA detention')+R(U['externment-tadipar-order-challenge'],'Externment (tadipar)')+"\t\t\t),\n"
m=m[:i]+new+m[j:]
if 'Bail in economic offences' not in m[:m.index("'Bombay High Court' => array(")]:
    a="'/bail-rejected-sessions-court-pune-what-next/' => 'Bail refused: what next',\n"; m=rep(m,a,a+"\t\t\t\t'/economic-offences-bail-bombay-high-court/'    => 'Bail in economic offences',\n")
if '14a-cc' not in m: pass
if 'akc-mx-h' not in m:
    m=rep(m,"foreach ( $items as $u => $t ) { $h .= $a( $u, $t ); }","foreach ( $items as $u => $t ) { $h .= 0 === strpos( $u, 'h:' ) ? '<p class=\"akc-mx-h\">' . esc_html( $t ) . '</p>' : $a( $u, $t ); }")
    m=rep(m,"/* The logo already links home;",".akc-mx-h{margin:16px 0 2px;font-family:'Inter',system-ui,sans-serif;font-size:.8rem;font-weight:600;letter-spacing:.04em;color:#E3C565}\n[id^=\"high-court\"]{scroll-margin-top:104px}\n/* The logo already links home;")
    m=rep(m,"  var x=m.querySelector('.mobile-nav-close'),was=false;","  var x=m.querySelector('.mobile-nav-close'),was=false;\n  m.addEventListener('click',function(e){var a=e.target.closest('a[href*=\"#\"]');if(a&&a.pathname===location.pathname){x.click();setTimeout(function(){var t=document.getElementById(a.hash.slice(1));if(t)t.scrollIntoView();},60);}});")
open(f,'w').write(m)
