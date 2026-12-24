import re,sys,os,json; sys.path[:0]=['../p18','../p26','../p38']
from fx import api,rep; from common import cta_en
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/eow-24dec'; os.makedirs(B,exist_ok=True)
J=lambda i,t:f'<a href="https://indiankanoon.org/doc/{i}/" target="_blank" rel="noopener">{t}</a>'
def get(t,i):
    f=f'{B}/{i}.json'
    if not os.path.exists(f):
        r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); json.dump({'type':t,'content':r['content']['raw'],'meta':{k:v for k,v in r['meta'].items() if 'rank_math' in k}},open(f,'w'),ensure_ascii=False,indent=1)
    return json.load(open(f))['content']
def tbl(h,rows): return '<div style="overflow-x:auto;"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
p=lambda x:f'<p>{x}</p>'; h2=lambda x,i='':f'<h2{" id="+chr(34)+i+chr(34) if i else ""}>{x}</h2>'; h3=lambda x:f'<h3>{x}</h3>'
HC='/practice-areas/eow-financial-crimes-defence/#high-court'; O={}
# 2578 service page
c=get('practice_area',2578)
assert c.count('Sections 336 to 338 BNS')==2
c=c.replace('Sections 336 to 338 BNS','Sections 336, 338 and 340 BNS')
c=rep(c,'<!-- /akc-in-short -->','<!-- /akc-in-short -->\n'+h2('EOW matters: what is your situation?')+tbl(['Your situation','What can be done'],[
['You received an EOW notice or call','Check which section it is under and prepare the documents. See <a href="/eow-economic-offence-wing-pune-summons/">what to do after an EOW notice</a>'],
['An FIR is registered, or arrest is likely','<a href="/practice-areas/anticipatory-bail/">Anticipatory bail</a> under Section 482 BNSS'],
['A family member has been arrested','Regular bail, first in the trial court or designated court, then in the <a href="#high-court">High Court</a>'],
['Your bank account is frozen','Application to the investigating officer or the court, or a <a href="#high-court">writ petition</a>'],
['Property attached under the MPID Act','Written objection before the designated court. See the <a href="/mpid-act-case-pune-bail-defence/">MPID Act guide</a>'],
['The dispute is really about a contract or a loan','<a href="/practice-areas/fir-quashing/">Quashing of the FIR</a>, or discharge after the charge-sheet'],
['You are the person who lost money','Complaint to the police or EOW with agreements, receipts and bank statements']]))
hs='\n'.join(['<!-- akc-hc-section -->',h2('EOW cases in the Bombay High Court','high-court'),
p('<strong>In short:</strong> Four kinds of EOW matters commonly reach the High Court: bail, quashing of the FIR, frozen bank accounts and MPID property attachment. Pune matters are heard in Mumbai.'),
tbl(['Matter','What to know'],[
['Anticipatory bail','Section 482 BNSS. The court looks at your own role, the money trail, the documents and whether custody is needed.'],
['Bail after arrest','Section 483 BNSS. In an MPID case too, a refusal by the designated court is followed by a bail application in the High Court, not an appeal under the MPID Act, according to an order of 30 March 2026 ('+J(156452356,'Bail Application No. 2259 of 2025')+').'],
['MPID attachment order','An appeal lies to the High Court within sixty days of the designated court’s order (Section 11, MPID Act).'],
['Quashing','Section 528 BNSS or Article 226. Possible where the FIR, read as it stands, shows no offence or is a civil dispute given a criminal colour.'],
['Frozen bank account','Writ petition, if the police or the trial court do not give relief.']]),
h3('What the court decided in recent cases'),
tbl(['Case','Result and reason'],[
['11 June 2026, '+J(123106479,'Anticipatory Bail Application No. 2533 of 2025')+' (MPID)','<strong>Refused.</strong> Several witnesses described the applicant’s role, and bank records showed substantial commission paid to them.'],
['7 March 2026, '+J(198793883,'Anticipatory Bail Application No. 195 of 2025')+' (cheating and breach of trust)','<strong>Granted.</strong> The applicant had interim protection, attended the EOW with a chartered accountant and gave the documents. Custody was not needed.'],
['8 July 2026, '+J(74850676,'Bail Application No. 106 of 2026')+' (MPID)','<strong>Granted.</strong> Limited role: added as a director at a spouse’s request, with no material that the applicant induced investors. In custody since July 2025.'],
['18 November 2026, '+J(132479001,'Writ Petition No. 1489 of 2024')+' (EOW Mumbai)','<strong>FIR quashed for three petitioners.</strong> A flat-booking money dispute already pending in civil suits. No act was attributed to the petitioners personally; being a director was not enough.']]),
p('These are other people’s cases, decided on their own facts. They show one pattern: <strong>your personal role and your documents matter more than the label “economic offence”</strong>. Read more on <a href="/economic-offences-bail-bombay-high-court/">bail in economic offences at the Bombay High Court</a>.'),
h3('Can the EOW freeze a bank account on its own?'),
p('This is now argued often, and the rulings do not all go one way:'),
'<ul><li><strong>For the account holder:</strong> on 20 November 2025 a Division Bench at Nagpur held that the police cannot debit freeze an account under Section 106 BNSS, and may proceed under Section 107, which needs an order of the court or Magistrate ('+J(54011511,'Criminal Writ Petition No. 321 of 2025')+'). On 26 November 2026 the High Court in Mumbai followed it and ordered the accounts of a diamond trader, who was not an accused, to be released ('+J(189509853,'Writ Petition No. 2811 of 2026')+').</li><li><strong>For the investigation:</strong> on 30 July 2026 a Division Bench at Aurangabad refused relief in an EOW investor case, although the notices quoted the wrong sections, because it found the company involved in the alleged fraud ('+J(161074351,'Criminal Writ Petition No. 393 of 2026')+').</li></ul>',
p('So the first questions are which section the police used, whether you are an accused, and how much of the money is disputed. See also <a href="/bank-account-frozen-cyber-police-maharashtra/">bank account frozen by police</a>.'),'<!-- /akc-hc-section -->'])
faq='\n'.join([cta_en('Received an EOW notice, or worried about arrest?','Speak to Adv. Akash R. Chikate, Shivajinagar, Pune, before you appear or hand over documents. Keep the notice, agreements and bank statements ready.','Hello, I need advice on an EOW matter in Pune.'),
h2('Frequently asked questions'),
h3('Do I need a lawyer for an EOW enquiry in Pune?'),p('The law does not require one, but take advice before you give a statement or documents. What you say at the enquiry stage can shape the FIR, the bail application and the trial.'),
h3('Is an MPID Act case bailable?'),p('Treat it as a case with a real risk of arrest and act early. The Act has no special bar on bail like the one in the PMLA; the ordinary bail provisions apply. See the <a href="/mpid-act-case-pune-bail-defence/">MPID Act guide</a>.'),
h3('I was only a director, agent or employee. Can I still be named?'),p('Yes, people in all these positions are named in FIRs. The position alone does not prove the offence. What matters is what you did, what you knew and whether money came to you, so collect appointment papers, emails and bank statements early.'),
h3('Will returning the money end the case?'),p('Not by itself. Repayment or a deposit in court can help in bail or a settlement, but the FIR ends only when a court quashes it or the case is otherwise closed. Take advice before you pay or sign anything.'),
h3('Which court hears EOW cases in Pune?'),p('Most cheating and breach of trust cases go to the Magistrate’s court. MPID cases go to the designated court, which is a Sessions Court. Bail and quashing can then go to the Bombay High Court in Mumbai.')])
O[('practice_area',2578)]=c.rstrip()+'\n\n'+hs+'\n\n'+faq+'\n'
# 2598 guide
g=get('posts',2598)
R=[('and seizure or freezing of accounts or property, for example under Section 106 BNSS (old Section 102 CrPC).','and seizure of property under Section 106 BNSS (old Section 102 CrPC) or attachment of suspected proceeds of crime through the court under Section 107 BNSS. Whether police can freeze a bank account without a Magistrate’s order is <a href="'+HC+'">disputed in the High Court</a>.'),
('In Pune, the EOW operates alongside the CBI, SFIO (Serious Fraud Investigation Office), and ED (Enforcement Directorate). EOW typically investigates:','The CBI, SFIO (Serious Fraud Investigation Office), ED (Enforcement Directorate) and SEBI are separate central agencies with their own powers. The EOW typically investigates:'),
('<li>Money laundering (often jointly with the ED under PMLA)</li><li>Insider trading and securities fraud</li></ul>','</ul>\n<!-- /wp:list -->\n<!-- wp:paragraph -->\n<p>Money laundering is investigated by the ED under the PMLA, and insider trading by SEBI. An EOW case can lead to a separate case by those agencies.</p>\n<!-- /wp:paragraph -->\n<!-- wp:heading -->\n<h2>EOW Pune: which office has called you?</h2>\n<!-- /wp:heading -->\n<!-- wp:paragraph -->\n<p>There is more than one. Pune City Police, Pimpri-Chinchwad Police and Pune Rural Police are separate forces, and the State CID also handles economic offences. The office address, the officer’s name and the case or application number should be on your notice. Go by those details. If the notice came by phone or WhatsApp, confirm it with the police through their official website before you go, pay or share documents. <a href="/police-notice-whatsapp-how-to-verify-digital-arrest-scam/">How to check whether a police notice is real</a>.</p>\n<!-- /wp:paragraph -->@@'),
('You are not yet an accused. Do <strong>not</strong> go without a lawyer.','You may not be an accused yet. Check the section on the notice and take legal advice before you go.'),
('Never ignore an EOW notice — this typically results in an arrest warrant. But also never attend without a lawyer. Your lawyer will:','Do not ignore an EOW notice. If it is a Section 35(3) BNSS notice and you do not comply, the police may arrest you for the offence named in it (Section 35(6)). If you comply, you are not to be arrested for that offence unless the officer records reasons. Take advice before you attend. A lawyer can:'),
('Accompany you to questioning (you have the right to have your lawyer present)','Go with you to the EOW office. An arrested person has the right to meet an advocate during interrogation, though not throughout it (Section 38 BNSS). Whether a lawyer may sit in on questioning before arrest is up to the officer, unless a court orders it'),
('Advise on your right to remain silent on self-incriminating questions','Explain how to answer. You must answer truthfully, but you need not answer a question if the answer would tend to expose you to a criminal charge (Section 180(2) BNSS)'),
('Failure to comply, however, can result in the EOW applying for an arrest warrant before the Magistrate. Always respond through a lawyer — do not ignore the notice, and do not attend alone.','Not complying is risky, however: with a Section 35(3) BNSS notice it can lead to arrest. Do not ignore the notice, and take legal advice before you attend.'),
('You should not refuse outright — the EOW can seek a court order compelling production. However, you have the right against self-incrimination under Article 20(3) of the Constitution, which means you cannot be compelled to produce documents that would incriminate you personally. Your lawyer will advise on which documents can be produced safely and which are covered by constitutional protection.','Do not simply refuse. Under Section 94 BNSS the police can call for documents in writing and a court can issue a summons for them. Article 20(3) of the Constitution protects an accused person from being compelled to give evidence against themselves, but it does not cover every document. In '+J(1626264,'State of Bombay v. Kathi Kalu Oghad')+' (1961) the Supreme Court said that merely producing a document which does not contain the accused’s own statement from personal knowledge is not self-incrimination. Ask a lawyer to go through the list, give copies where possible and take a dated receipt.'),
('Ignoring an EOW notice typically leads to: (1) a bailable or non-bailable warrant being issued against you by the Magistrate, (2) a lookout circular preventing you from leaving the country, and (3) your non-cooperation being used against you during investigation. Always engage a lawyer and respond to the notice within the stipulated timeframe.','It depends on the notice. If it is a Section 35(3) BNSS notice, you can be arrested. The police may also ask the Magistrate for a warrant in a serious case or request a look out circular, and non-cooperation can be used against you when bail is argued. If you cannot attend on the date, write to the officer before it, give the reason and ask for another date.'),
]
for a,b in R: g=rep(g,a,b)
g=g.replace('<!-- /wp:paragraph -->@@\n<!-- /wp:list -->','<!-- /wp:paragraph -->'); assert '@@' not in g
a='<li><a href="https://advocateakashchikate.com/mpid-act-case-pune-bail-defence/">'
g=rep(g,a,f'<li><a href="{HC}">EOW cases in the Bombay High Court: bail, quashing and frozen accounts</a></li>'+a)
O[('posts',2598)]=g
# 2913 bank freeze
b=get('posts',2913)
b=rep(b,'<p>High Courts have, in a number of cases, criticised blanket freezes','<p><strong>Important change under the BNSS:</strong> on 20 November 2025 a Division Bench of the Bombay High Court (Nagpur) held that the police have no power to debit freeze an account under Section 106, and may proceed under Section 107 BNSS, which needs an order of the court or Magistrate ('+J(54011511,'Criminal Writ Petition No. 321 of 2025')+'). It said banks can mark a lien on the disputed amount. The High Court followed this on 26 November 2026 and released the accounts of a trader who was not an accused ('+J(189509853,'Writ Petition No. 2811 of 2026')+'). But on 30 July 2026 another Division Bench refused to release a company’s accounts in an investor fraud case ('+J(161074351,'Criminal Writ Petition No. 393 of 2026')+'). So the section used, and whether you are an accused, both matter.</p>\n<p>High Courts have, in a number of cases, criticised blanket freezes')
b=rep(b,'So the police can ask a bank to freeze an account. The power has limits:','Police have relied on this to ask banks to freeze accounts, but the power has limits:')
b=rep(b,'without reasons or without reporting to the Magistrate</td>','without reasons, without reporting to the Magistrate, or without an order under Section 107 BNSS</td>')
O[('posts',2913)]=b
h=get('posts',3202)
h=rep(h,'इसलिए पुलिस बैंक से खाता फ़्रीज़ करवा सकती है। लेकिन इस अधिकार की सीमाएँ हैं:','पुलिस इसी आधार पर बैंक से खाते फ़्रीज़ करवाती रही है, लेकिन इस अधिकार की सीमाएँ हैं:')
h=rep(h,'<p>कई मामलों में हाई कोर्ट्स ने ऐसे','<p><strong>BNSS में अहम बदलाव:</strong> 20 नवंबर 2025 को बॉम्बे हाई कोर्ट (नागपुर, दो जजों की बेंच) ने कहा कि पुलिस धारा 106 में खाते को debit freeze नहीं कर सकती। इसके लिए धारा 107 BNSS का रास्ता है, जिसमें कोर्ट या मजिस्ट्रेट का आदेश ज़रूरी है ('+J(54011511,'Criminal Writ Petition No. 321 of 2025')+')। बैंक विवादित रकम पर lien लगा सकता है। 26 नवंबर 2026 को हाई कोर्ट ने यही मानते हुए एक व्यापारी के खाते खोलने का आदेश दिया, जो आरोपी नहीं था ('+J(189509853,'Writ Petition No. 2811 of 2026')+')। लेकिन 30 जुलाई 2026 को दो जजों की दूसरी बेंच ने निवेशकों से धोखाधड़ी के एक मामले में कंपनी के खाते खोलने से इनकार किया ('+J(161074351,'Criminal Writ Petition No. 393 of 2026')+')। इसलिए देखें कि किस धारा में रोक लगी है और आप आरोपी हैं या नहीं।</p>\n<p>कई मामलों में हाई कोर्ट्स ने ऐसे')
O[('posts',3202)]=h
m=get('posts',2939)
O[('posts',2939)]=rep(m,'पोलीस तपासादरम्यान BNSS कलम 106 (जुने CrPC 102) अंतर्गत संशयित खाते गोठवू शकतात.','तक्रारीनंतर बँक वादग्रस्त रकमेवर लीन (रोख) लावू शकते. संशयित खाते गोठवण्यासाठी BNSS कलम 107 अंतर्गत न्यायालयाचा किंवा दंडाधिकाऱ्यांचा आदेश लागतो, असे मुंबई उच्च न्यायालयाच्या नागपूर खंडपीठाने 20 नोव्हेंबर 2025 रोजी म्हटले आहे ('+J(54011511,'Criminal Writ Petition No. 321 of 2025')+').')
e=get('posts',2827); i=e.find('<h2'); assert i>0
O[('posts',2827)]=e[:i]+p(f'<strong>Is your case with the EOW?</strong> See <a href="{HC}">EOW cases in the Bombay High Court: recent bail, quashing and frozen-account orders</a>.')+'\n\n'+e[i:]
l=get('pages',2814); a='style="font-weight:600;">Family Court appeal and transfer</a></li>'
O[('pages',2814)]=rep(l,a,a+f'\n<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">EOW or MPID case, or a bank account frozen by police<br><a href="{HC}" style="font-weight:600;">EOW cases in the High Court</a></li>')
if __name__=='__main__':
    for (t,i),x in O.items(): print(t,i,len(get(t,i)),'->',len(x))
    if 'go' in sys.argv:
        for (t,i),x in O.items():
            d={'content':x}
            if i==2578: d['meta']={'rank_math_title':'EOW Lawyer in Pune: Economic Offences and MPID Act Cases','rank_math_description':'EOW lawyer in Pune for economic offences: notices, anticipatory bail, MPID Act, frozen accounts and quashing in the Bombay High Court. Shivajinagar.','rank_math_focus_keyword':'eow lawyer pune, economic offences lawyer pune, mpid act lawyer pune'}
            api(f'/wp-json/wp/v2/{t}/{i}',d)
        print('saved')
