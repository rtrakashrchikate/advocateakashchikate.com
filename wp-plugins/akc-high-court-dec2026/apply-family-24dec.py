import re,sys,os,json; sys.path[:0]=['../p18','../p26','../p38']
from fx import api,rep; from common import cta_en; from tx import tx
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/family-24dec'; os.makedirs(B,exist_ok=True)
J=lambda i,t:f'<a href="https://indiankanoon.org/doc/{i}/" target="_blank" rel="noopener">{t}</a>'
def get(t,i):
    f=f'{B}/{i}.json'
    if not os.path.exists(f):
        r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); json.dump({'type':t,'content':r['content']['raw'],'meta':{k:v for k,v in r['meta'].items() if 'rank_math' in k}},open(f,'w'),ensure_ascii=False,indent=1)
    return json.load(open(f))['content']
def tbl(h,rows): return '<div style="overflow-x:auto;"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
p=lambda x:f'<p>{x}</p>'; h2=lambda x,i='':f'<h2{" id="+chr(34)+i+chr(34) if i else ""}>{x}</h2>'; h3=lambda x:f'<h3>{x}</h3>'
HC='/practice-areas/family-law-divorce/#high-court'
c=get('practice_area',2573)
c=rep(c,'<!-- /akc-in-short -->','<!-- /akc-in-short -->\n'+h2('Family Court matters: what do you need?')+tbl(['Your situation','What can be filed'],[
['Both of you agree to separate','<a href="/mutual-consent-divorce-pune/">Mutual consent divorce</a>, Section 13B'],
['Only one of you wants the divorce','Contested petition, Section 13. See <a href="/how-to-file-divorce-pune/">how to file for divorce</a>'],
['You need monthly support during the case','Interim maintenance, Section 24 (either spouse), or Section 144 BNSS (wife, children, parents)'],
['Dispute about where the children live, or visits','Custody or access application. See <a href="/child-custody-after-divorce-pune-family-court/">how custody is decided</a>'],
['You received a divorce notice or summons','Written reply, and your own claims if any'],
['The case is filed in a far-off city, or you want to appeal','<a href="#high-court">Bombay High Court</a>']]))
def sub(pat,new):
    global c; n=len(re.findall(pat,c,re.S)); assert n==1,(pat[:60],n); c=re.sub(pat,lambda m:new,c,flags=re.S)
sub(r'(?:<strong>)?Interim maintenance under Section 144, BNSS(?:</strong>)?(?:(?!</li>|</p>).)*?if circumstances change\.','<strong>Interim maintenance under Section 24, Hindu Marriage Act</strong> can be sought by either spouse who does not have enough independent income, while the case is pending.</li>\n<li><strong>Maintenance under Section 144 BNSS</strong> (old Section 125 CrPC) is for a wife, children and parents who cannot maintain themselves, whatever their religion. A husband cannot claim under it. It can be varied later if circumstances change.')
sub(r'Family law matters involving spouses ordinarily resident in Pune are filed before the','A Pune court can hear a divorce case if the marriage took place here, the other spouse lives here, the couple last lived together here, or the wife is filing and lives here (Section 19, Hindu Marriage Act). Such matters go to the')
hs='\n'.join(['<!-- akc-hc-section -->',h2('Family matters in the Bombay High Court','high-court'),
p('<strong>In short:</strong> The Bombay High Court hears appeals from the Family Court, requests to move a case to another city, and petitions to quash a 498A case after a settlement.'),
tbl(['Matter','What to know'],[
['Appeal against a Family Court decision','It lies to the High Court on facts and law, but not against an interim order or a decree passed by consent (Section 19, Family Courts Act). A Full Bench held on 1 December 2016 that the limit for an appeal in a Hindu Marriage Act case is 90 days, not 30 ('+J(70905829,'Family Court Appeal No. 161 of 2013')+').'],
['Moving the case to another city','The High Court can transfer a case within Maharashtra under Section 24 CPC. It looks at both sides’ means and circumstances, and generally at the wife’s convenience. Each case is decided on its own facts.'],
['Closing a 498A case after settlement','<a href="/practice-areas/fir-quashing/">Quashing petition</a> under Section 528 BNSS. The FIR cannot simply be withdrawn.'],
['A child has been taken away','In a suitable case, a <a href="/bombay-high-court-lawyer-pune/habeas-corpus-petition/">habeas corpus petition</a>.']]),
p('<strong>Two recent transfer orders:</strong>'),
'<ul><li><strong>28 January 2026:</strong> a divorce case filed in the Family Court, Pune was moved to Parbhani. The wife lived there with a young child, about 450 km away ('+J(144321934,'Misc. Civil Application No. 214 of 2025')+').</li><li><strong>22 December 2026:</strong> a case was moved from Nashik to Kalyan. The wife had no income and a sick father, and another case between the couple was already in Kalyan ('+J(190868348,'Misc. Civil Application (Stamp) No. 23036 of 2026')+').</li></ul>',
p('If the two courts are in different states, the request goes to the Supreme Court. Appeal and transfer time limits are strict, so take advice as soon as you receive the order or notice.'),'<!-- /akc-hc-section -->'])
faq='\n'.join([cta_en('Need advice on a divorce, custody or maintenance matter?','Speak to Adv. Akash R. Chikate, Shivajinagar, Pune. Keep any notice, court papers and the next date ready.','Hello, I need advice on a family court matter in Pune.'),
h2('Frequently asked questions'),
h3('Do I need a lawyer in the Family Court, Pune?'),p('You can appear in person. Under Section 13 of the Family Courts Act, a party cannot insist on a lawyer as a matter of right, so the court’s permission is needed. A lawyer can advise you, draft the papers and prepare the evidence.'),
h3('I received a divorce notice. What should I do first?'),p('Check whether it is a lawyer’s notice or a court summons, and note the date on it. Do not ignore a court summons, because the case can go ahead without you. Collect your marriage papers, income proof and messages, and take advice before you reply.'),
h3('Can one lawyer handle both the divorce and the 498A case?'),p('Yes. The two cases run in different courts, but what is said or settled in one affects the other. This office handles both family and criminal matters.'),
h3('How are fees decided?'),p('They depend on the type of case, whether it is contested and which court hears it. See <a href="/legal-fees-consultation/">legal fees and consultation</a>. To compare lawyers, read <a href="/how-to-choose-family-lawyer-pune/">how to choose a family lawyer in Pune</a>.')])
c=c.rstrip()+'\n\n'+hs+'\n\n'+faq+'\n'
g=get('posts',2829); a='<h2>1. Do They Practise Regularly at Family Court?</h2>'
g=rep(g,a,p('<strong>Looking for a lawyer now?</strong> See <a href="/practice-areas/family-law-divorce/">family and divorce lawyer in Pune: Family Court and High Court matters</a>.')+'\n\n'+a)
h=get('pages',2814); a='style="font-weight:600;">Discharge in the High Court</a></li>'
h=rep(h,a,a+f'\n<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">Family Court decision, or a divorce case in a far-off city<br><a href="{HC}" style="font-weight:600;">Family Court appeal and transfer</a></li>')
x=tx('d70905829.html'); print(x[-2600:-700])
if 'go' in sys.argv:
    api('/wp-json/wp/v2/practice_area/2573',{'content':c,'meta':{'rank_math_title':'Family and Divorce Lawyer in Pune | Family Court Matters','rank_math_description':'Family and divorce lawyer in Pune: mutual and contested divorce, maintenance, child custody, Family Court appeals and case transfer. Shivajinagar office.','rank_math_focus_keyword':'family lawyer in pune, divorce lawyer in pune, mutual divorce lawyer in pune'}})
    api('/wp-json/wp/v2/posts/2829',{'content':g}); api('/wp-json/wp/v2/pages/2814',{'content':h})
    print(api('/wp-json/rankmath/v1/in/submitUrls',{'urls':'\n'.join('https://advocateakashchikate.com/'+u for u in ('practice-areas/family-law-divorce/','how-to-choose-family-lawyer-pune/','bombay-high-court-lawyer-pune/'))}))
print('ready')
