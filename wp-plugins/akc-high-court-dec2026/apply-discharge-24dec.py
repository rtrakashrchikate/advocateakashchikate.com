import re,sys,os,json; sys.path[:0]=['../p18','../p26','.']
from fx import api,rep
from common import cta_en
from tx import tx
R='/home/user/advocateakashchikate.com'; B=R+'/advocateakashchikate.com-audit/backups/discharge-24dec'; os.makedirs(B,exist_ok=True)
J=lambda i,t:f'<a href="https://indiankanoon.org/doc/{i}/" target="_blank" rel="noopener">{t}</a>'
def get(t,i):
    f=f'{B}/{i}.json'
    if not os.path.exists(f):
        r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); json.dump({'type':t,'content':r['content']['raw'],'meta':{k:v for k,v in r['meta'].items() if 'rank_math' in k}},open(f,'w'),ensure_ascii=False,indent=1)
    return json.load(open(f))['content']
def tbl(h,rows): return '<div style="overflow-x:auto;"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
p=lambda x:f'<p>{x}</p>'; h2=lambda x,i='':f'<h2{" id="+chr(34)+i+chr(34) if i else ""}>{x}</h2>'; h3=lambda x:f'<h3>{x}</h3>'
RAI=J(133099424,'<em>Dr. Anand Rai v. State of Madhya Pradesh</em>'); ASIAN=J(172610348,'<em>Asian Resurfacing v. CBI</em>'); SAMAL=J(1360078,'<em>Union of India v. Prafulla Kumar Samal</em>'); PADHI=J(7496,'<em>State of Orissa v. Debendra Nath Padhi</em>'); SAJITH=J(11052679,'<em>Sajith v. State of Kerala</em>'); KAR=J(48626483,'Karnataka High Court')
B1=J(190743900,'Criminal Revision Application No. 27 of 2025'); B2=J(27663981,'Criminal Revision Application No. 121 of 2025')
HC='/practice-areas/discharge-application/#high-court'
# quotations, machine-checked
Q={133099424:['not a technical indulgence but an essential safeguard'],172610348:['patent error of jurisdiction']}
n=lambda s:re.sub(r'[^a-z0-9]+',' ',s.lower())
for d,qs in Q.items():
    for q in qs: assert n(q) in n(tx(f'd{d}.html')),q

# ---------- 2582 practice page
c=get('practice_area',2582); assert c.count('Section 272 BNSS')==2; c=c.replace('Section 272 BNSS','Section 268 BNSS')
c=rep(c,'<h2>What a Discharge Application Actually Involves</h2>',h2('Which section applies, and by when')+tbl(['Type of case','Section and time limit'],[
 ['Sessions case','Section 250 BNSS (old 227 CrPC)<br>Within 60 days of commitment'],
 ['Magistrate warrant case on a police charge-sheet','Section 262 BNSS (old 239 CrPC)<br>Within 60 days of getting the copies'],
 ['Warrant case on a private complaint','Section 268 BNSS (old 245 CrPC)<br>No 60-day limit in the section']])+p('A summons case does not have a discharge stage of this kind. Ask your lawyer what is available in that case.')+'\n\n<h2>What a Discharge Application Actually Involves</h2>')
m=re.search(r'<h2>What the Court Actually Weighs</h2>.*?(?=<h2>The Process</h2>)',c,re.S)
c=c.replace(m[0],h2('What the Court Actually Weighs')+'\n'+p(f'The judge does not decide guilt at this stage and does not hold a mini-trial. The judge can sift the charge-sheet for a limited purpose: to see whether it raises a <strong>grave suspicion</strong> against you. If it raises only some suspicion, the judge can discharge you ({SAMAL}, Supreme Court, 6 November 1978). The Supreme Court repeated this test on 10 February 2026 and called discharge “not a technical indulgence but an essential safeguard” ({RAI}).')+p(f'The court looks at the prosecution’s papers. The accused normally has no right to produce his own documents at this stage ({PADHI}, Supreme Court, 29 November 2004). The court can also consider a legal bar, such as missing sanction or limitation.')+'\n\n')
hs='\n'.join(['<!-- akc-hc-section -->',h2('Discharge refused: going to the Bombay High Court','high-court'),
p('<strong>In short:</strong> If the Sessions Court refuses discharge, you can file a criminal revision in the Bombay High Court. Move quickly, because the trial court can go on to frame the charge.'),
tbl(['Who refused discharge','Where to go'],[['Magistrate','Revision in the Sessions Court or the High Court. You get only one: after choosing one, you cannot file the same revision in the other (Section 438(3) BNSS).'],['Sessions Court or Special Court','Bombay High Court. In a <a href="/practice-areas/sc-st-atrocities-act-defence/">SC/ST Act case</a>, check first whether an appeal under Section 14A applies.']]),
h3('What the Bombay High Court has done'),
ul(f'<strong>18 November 2025:</strong> the trial court framed the charge while the revision was still pending. The High Court held that the revision could still be heard in those circumstances, and allowed it ({B1}, Aurangabad).',
f'<strong>1 September 2026:</strong> the trial court had refused discharge because the offence was serious and the applicants were relatives of the main accused. The High Court set the order aside, because the papers did not raise any grave suspicion against them ({B2}, Nagpur).'),
h3('The limits'),
p(f'The High Court does not re-examine the evidence. In {ASIAN} (28 March 2018), the Supreme Court said a challenge to an order framing charge should be entertained only rarely, to correct a “patent error of jurisdiction”. So the revision must show a clear legal mistake, not just a different view of the facts. Filing a revision does not stop the trial by itself; a stay has to be asked for.'),
h3('Papers to collect'),
ul('Certified copy of the order refusing discharge','Discharge application and the prosecution’s reply','Complete charge-sheet, with statements and documents','Order framing charge, if one has been passed','Next date in the trial court'),
p('See also: <a href="/bombay-high-court-lawyer-pune/criminal-revision/">criminal revision and its time limit</a> · <a href="/practice-areas/fir-quashing/">FIR and charge-sheet quashing</a> · <a href="/bombay-high-court-lawyer-pune/">all High Court matters</a>'),
'<!-- /akc-hc-section -->'])
faq='\n'.join([cta_en('Charge-sheet received, or discharge refused?','Speak to Adv. Akash R. Chikate, Shivajinagar, Pune. Keep the charge-sheet, the date you received it and the next court date ready.','Hello, I need advice about a discharge application in a criminal case.'),
h2('Frequently asked questions'),
h3('Can I file for discharge after 60 days?'),
p(f'Possibly. The Kerala High Court held that the 60-day limit in Section 250 is not mandatory, so a late application can still be considered ({SAJITH}, 3 September 2024). The {KAR} agreed on 27 March 2026. These are not Bombay High Court rulings, so treat 60 days as your deadline and explain any delay in the application.'),
h3('Discharge or quashing: which one?'),
p('Discharge is decided by the trial court on the charge-sheet, before charges are framed. Quashing is decided by the High Court under Section 528 BNSS and can be sought earlier, including when the parties have settled. The right choice depends on the stage and the reason.'),
h3('Do I have to surrender or be in custody to apply?'),
p('Discharge does not depend on being in custody. If you are on bail, keep following the bail conditions and attend every date until the court passes its order.'),
h3('Is discharge the same as acquittal?'),
p('No. Discharge comes before the trial, because the papers are not enough to go ahead. Acquittal comes after the trial. For the general explanation, see <a href="/discharge-application-criminal-case-india/">discharge application under BNSS</a>.')])
c=c.rstrip()+'\n\n'+hs+'\n\n'+faq+'\n'; P2582=c

# ---------- 2600 explainer
e=get('posts',2600)
def para(e,start,new):
    ms=[m for m in re.finditer(r'<p[^>]*>.*?</p>',e,re.S) if re.sub('<[^>]+>','',m[0]).strip().startswith(start)]; assert len(ms)==1,(start,len(ms)); return e[:ms[0].start()]+new+e[ms[0].end():]
e=para(e,'The Supreme Court in Union of India v. Prafulla',p(f'In {SAMAL} (6 November 1978), the Supreme Court held that the judge can sift the material for a limited purpose: to see whether a prima facie case is made out. If the material shows a <strong>grave suspicion</strong> that is not explained, the charge is framed. If it shows only some suspicion, the judge can discharge the accused.'))
e=para(e,'The standard is not proof beyond reasonable doubt',p(f'This is not proof beyond reasonable doubt, which is the test for conviction. The judge must not hold a mini-trial. The Supreme Court repeated these limits on 10 February 2026 ({RAI}). Whether a witness is truthful is normally left for the trial.'))
e=rep(e,'Witnesses named are unreliable or have contradicted themselves','The statements, read as they are, do not connect you with the offence')
e=para(e,'If the Sessions Court rejects the discharge application',p(f'If the Sessions Court rejects the application, the order can be challenged by a revision in the Bombay High Court. File it quickly, before the charge is framed if possible. On 18 November 2025 the High Court heard and allowed a revision even though the charge had been framed while it was pending ({B1}). See <a href="{HC}">discharge refused: going to the Bombay High Court</a>.'))
e=para(e,'Yes. The State or complainant can challenge a discharge order',p('A discharge order can be challenged by revision before the Sessions Court or the High Court, depending on which court passed it. The higher court looks for a legal error; it does not hold a trial on the papers.'))
e=para(e,'A discharge application under S.250 BNSS is filed after',p(f'In a sessions case, after commitment and before the charge is framed. Section 250 BNSS gives 60 days from commitment. Before a Magistrate, Section 262 gives 60 days from receiving the copies. The Kerala High Court has held that the 60 days in Section 250 is not mandatory ({SAJITH}, 3 September 2024), but do not rely on that: file in time.'))
hi='\n'.join(['<!-- wp:html -->',h2('Discharge application in BNSS in Hindi (डिस्चार्ज अर्जी क्या है)','hindi'),
p('<strong>सीधा जवाब:</strong> डिस्चार्ज अर्जी में आरोपी कोर्ट से कहता है कि चार्जशीट में मुकदमा चलाने लायक आधार नहीं है, इसलिए आरोप तय होने से पहले ही उसे केस से मुक्त किया जाए। अर्जी मंज़ूर हो तो उस आरोपी के खिलाफ ट्रायल नहीं चलता।'),
tbl(['केस','धारा और समय'],[['सेशन्स कोर्ट का केस','धारा 250 BNSS (पुरानी 227 CrPC)<br>कमिटमेंट से 60 दिन'],['मजिस्ट्रेट के सामने पुलिस चार्जशीट वाला वारंट केस','धारा 262 BNSS (पुरानी 239 CrPC)<br>कागज़ों की कॉपी मिलने से 60 दिन'],['निजी शिकायत वाला वारंट केस','धारा 268 BNSS (पुरानी 245 CrPC)']]),
ul('<strong>कोर्ट क्या देखता है:</strong> चार्जशीट से गंभीर शक (grave suspicion) बनता है या नहीं। इस समय गवाह सच्चा है या झूठा, यह आम तौर पर तय नहीं होता।','<strong>डिस्चार्ज और बरी होने में फर्क:</strong> डिस्चार्ज ट्रायल से पहले होता है, बरी (acquittal) ट्रायल के बाद।',f'<strong>अर्जी खारिज हो जाए तो:</strong> सेशन्स कोर्ट के आदेश के खिलाफ <a href="{HC}">बॉम्बे हाई कोर्ट में रिवीज़न</a> दाखिल किया जा सकता है।'),'<!-- /wp:html -->'])
ms=[m for m in re.finditer(r'(<!-- wp:heading[^>]*-->\s*)?<h2[^>]*>\s*Frequently Asked Questions',e)]; assert len(ms)==1
e=e[:ms[0].start()]+hi+'\n\n'+e[ms[0].start():]

# ---------- links
h=get('pages',2814); a='style="font-weight:600;">Criminal revision</a></li>'
h=rep(h,a,a+f'\n<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">Discharge refused by the Sessions Court<br><a href="{HC}" style="font-weight:600;">Discharge in the High Court</a></li>')
r=get('pages',3559); a='<li>Refusal of <a href="/discharge-application-criminal-case-india/">discharge</a>, or an order framing charge.'; r=rep(r,a,f'<li>Refusal of <a href="/discharge-application-criminal-case-india/">discharge</a>, or an order framing charge. See <a href="{HC}">discharge refused: going to the High Court</a>.')
f='../p31/menu_snippet.php'; s=open(f).read()
if HC not in s:
    a="'/bombay-high-court-lawyer-pune/criminal-revision/' => 'Criminal revision',\n"; open(f,'w').write(rep(s,a,a+f"\t\t\t\t'{HC}' => 'Discharge refused',\n"))
if 'go' in sys.argv:
    api('/wp-json/wp/v2/practice_area/2582',{'content':P2582,'meta':{'rank_math_description':'Discharge application in Pune: Section 250, 262 or 268 BNSS, the 60-day limit, what the court checks, and going to the Bombay High Court if it is refused.'}})
    api('/wp-json/wp/v2/posts/2600',{'content':e}); api('/wp-json/wp/v2/pages/2814',{'content':h}); api('/wp-json/wp/v2/pages/3559',{'content':r})
    print(api('/wp-json/code-snippets/v1/snippets/'+open('../p31/sid').read().strip(),{'code':re.sub(r'^<\?php\s*','',open(f).read())}).get('active'))
    print(api('/wp-json/rankmath/v1/in/submitUrls',{'urls':'\n'.join('https://advocateakashchikate.com/'+x for x in ('practice-areas/discharge-application/','discharge-application-criminal-case-india/','bombay-high-court-lawyer-pune/'))}))
print('ready')
