import re,sys,os,json; sys.path[:0]=['../p18']
from fx import api,rep
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/ndps-24dec'; os.makedirs(B,exist_ok=True)
J=lambda i,t:f'<a href="https://indiankanoon.org/doc/{i}/" target="_blank" rel="noopener">{t}</a>'
def get(t,i):
    f=f'{B}/{i}.json'
    if not os.path.exists(f):
        r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); json.dump({'type':t,'content':r['content']['raw'],'meta':{k:v for k,v in r['meta'].items() if 'rank_math' in k}},open(f,'w'),ensure_ascii=False,indent=1)
    return json.load(open(f))['content']
def tbl(h,rows): return '<div style="overflow-x:auto;"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
p=lambda x:f'<p>{x}</p>'; h2=lambda x,i='':f'<h2{" id="+chr(34)+i+chr(34) if i else ""}>{x}</h2>'; h3=lambda x:f'<h3>{x}</h3>'
G='/ndps-act-bail-pune/'
c=get('practice_area',2569)
c=rep(c,'<!-- /akc-in-short -->','<!-- /akc-in-short -->\n'+h2('NDPS case in Pune: what is your situation?')+tbl(['Your situation','What can be done'],[
['Someone was arrested today','Get the FIR, panchnama and arrest memo, and have a lawyer at the first remand. Check the time of arrest and whether the grounds were given in a language the person understands.'],
['Small quantity, or personal use only','Bail under the ordinary rules. A person who volunteers for treatment may get protection from prosecution under Section 64A.'],
['Intermediate quantity','Bail under the ordinary rules. Section 37 does not apply.'],
['Commercial quantity','Bail under the <a href="'+G+'">Section 37 test</a>, or default bail if the chargesheet is late'],
['Nothing was found on you, but a co-accused named you','Anticipatory or regular bail. See the <a href="#recent-orders">recent orders</a> below, which went both ways.'],
['The Special Court refused bail','<a href="'+G+'#high-court">Bail application in the Bombay High Court</a>'],
['Your vehicle was seized','Application to the court for its return while the case is pending']]))
c=rep(c,'Before a court can grant bail in most NDPS cases (broadly, those not involving small quantities), it must be affirmatively satisfied of','It applies to commercial quantity and to offences under Sections 19, 24 and 27A. It does not apply to small or intermediate quantity. Where it applies, the Public Prosecutor must be heard, and if the application is opposed the court must be satisfied of')
c=rep(c,'the strict twin-condition test under Section 37 applies with full force to commercial-quantity (and, depending on the specific provision, intermediate-quantity) cases, while small-quantity matters are generally dealt with under a more accessible procedure and standard.','the strict test in Section 37 applies to commercial quantity. Small and intermediate quantity cases follow the ordinary bail rules, although the court still looks at the quantity, the role and any earlier cases.')
c=rep(c,'in personal search cases where it applies.</p>','in personal search cases where it applies. It covers a search of the body, not a bag the person is carrying (<em>Ranjan Kumar Chadha v. State of Himachal Pradesh</em>, 2023).</p>')
sec='\n'.join([h2('Recent NDPS bail orders: what decided them','recent-orders'),
p('These five orders are from 2026. The first two came from police stations in the Pune area, four days apart.'),
tbl(['Order','Result and reason'],[
['4 December 2026, '+J(29210000,'BA No. 4623 of 2026')+' (Shirgaon Parandwadi, Pimpri-Chinchwad)','<strong>Bail granted.</strong> 980 grams of opium was intermediate quantity, so Section 37 did not apply. Investigation was complete, the applicant had been in custody since March and had no earlier cases.'],
['8 December 2026, '+J(170482685,'BA No. 3232 of 2026')+' (Shirur, Pune)','<strong>Bail refused.</strong> Nothing was found on the applicant, but the case involved commercial quantity and the court found other material pointing to a conspiracy, beyond the co-accused’s statement.'],
['16 December 2026, '+J(179801363,'BA No. 576 of 2026')+' (Kurduwadi, Solapur)','<strong>Bail granted</strong> in a commercial quantity ganja case. The papers described the seized material inconsistently, and charge was not framed after 2 years and 2 months in custody. Two pending NDPS cases did not prevent bail.'],
['15 June 2026, '+J(3834659,'ABA No. 448 of 2026')+' (Wani, Nagpur Bench)','<strong>Anticipatory bail granted.</strong> The applicant was named only by a co-accused, and there were doubts about the seizure.'],
['21 April 2026, '+J(62147293,'ABA No. 215 of 2026')+' (Pusad, Nagpur Bench)','<strong>Anticipatory bail refused.</strong> The applicant was also named by a co-accused, but call records supported the link and the applicant was shown as absconding.']]),
p('The lesson: the same argument can win or lose. The quantity, the papers and whatever else links you to the drugs decide it. Every case turns on its own facts. For Section 37 in the High Court, see <a href="'+G+'#high-court">NDPS bail in the Bombay High Court</a>.')])
a='<h2>Defence Strategy: What Actually Gets Examined</h2>'; c=rep(c,a,sec+'\n'+a)
faq='\n'.join([h2('Questions families ask in NDPS cases'),
h3('Nothing was found on me. Can I still be arrested?'),p('Yes. Police often add people named by a co-accused, using conspiracy under Section 29. A co-accused’s statement alone is weak evidence, but call records, payments or messages can support it. Collect your own phone, travel and bank records early, and take advice on anticipatory bail before you are arrested.'),
h3('Which court hears NDPS cases in Pune?'),p('Offences punishable with more than three years go to the Special NDPS Court at the District and Sessions Court, Shivajinagar. Small quantity and consumption cases can go before a Magistrate. After the Special Court, a bail application can be filed in the Bombay High Court, Mumbai.'),
h3('My child is a student and was caught with a small quantity. What now?'),p('Get the panchnama and check the drug, the weight and the section used. Small quantity carries up to one year, and consumption alone up to six months or one year depending on the drug. Bail follows the ordinary rules. Section 64A can protect a person who volunteers for and completes de-addiction treatment. Do not sign blank or unread papers.'),
h3('Does an earlier NDPS case stop bail?'),p('Not automatically, but it makes it harder, because in commercial quantity cases the court must be satisfied that the person is not likely to offend while on bail. Disclose earlier cases honestly and state their result.')])
c=rep(c,'<h2 id="recent-orders">','<h2 id="recent-orders" style="scroll-margin-top:104px;">')
c=c.rstrip()+'\n\n'+faq+'\n'
b=get('practice_area',2566); m='<h2>'; 
O={('practice_area',2569):c}
if __name__=='__main__':
    n=re.sub(r'\s+',' ',open('../p39/d1727139.html',errors='ignore').read()); print(len(get('practice_area',2569)),'->',len(c)); print([b[max(0,x.start()-120):x.end()+160] for x in re.finditer('NDPS',b)][:4])
    from html import unescape
    t=unescape(re.sub('<[^>]+>',' ',n)); i=t.find('conveyance used in carrying'); print(t[i-60:i+650])
    for q in ('20. Punishment for contravention',): i=t.find(q); print(t[i:i+1100])
    if 'go' in sys.argv:
        api('/wp-json/wp/v2/practice_area/2569',{'content':c,'meta':{'rank_math_title':'NDPS Lawyer in Pune | NDPS Act Bail and Drug Case Defence','rank_math_description':'NDPS lawyer in Pune: bail in small, intermediate and commercial quantity cases, Section 37, anticipatory bail, and recent Bombay High Court orders.','rank_math_focus_keyword':'ndps lawyer pune, ndps act lawyer pune, ndps bail'}}); print('saved')
