import re,sys,os,json; sys.path[:0]=['../p18','../p26']
from fx import api,rep
from common import cta_en
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/divorce-hindi-24dec'; os.makedirs(B,exist_ok=True)
IK=lambda i,t:f'<a href="https://indiankanoon.org/doc/{i}/" target="_blank" rel="noopener"><em>{t}</em></a>'
def get(t,i):
    r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); p=f'{B}/{i}.json'
    if not os.path.exists(p): json.dump({'title':r['title']['raw'],'content':r['content']['raw'],'meta':{k:v for k,v in r['meta'].items() if 'rank_math' in k}},open(p,'w'),ensure_ascii=False,indent=1)
    return json.load(open(p))['content']
def tbl(head,rows):
    return '<div style="overflow-x:auto;"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
ol=lambda *a:'<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
p=lambda x:f'<p>{x}</p>'; h2=lambda x,i='':f'<h2{" id="+chr(34)+i+chr(34) if i else ""}>{x}</h2>'; h3=lambda x:f'<h3>{x}</h3>'

get('posts',2591)
D='\n'.join([
p('<strong>In short:</strong> To file for divorce in Pune, you present a petition to the Family Court at Shivajinagar. If both spouses agree, you file one joint petition under Section 13B of the Hindu Marriage Act. If only one spouse wants the divorce, that spouse files alone under Section 13 and must prove a legal ground such as cruelty or desertion. In both cases, one year must normally have passed since the marriage.'),
p('This page covers marriages under the Hindu Marriage Act, 1955, which also applies to Buddhists, Jains and Sikhs. The Special Marriage Act and other personal laws have their own rules.'),
h2('Two paths to divorce: which one applies to you?'),
tbl(['Mutual consent (Section 13B)','Contested (Section 13)'],[
['Both spouses sign one joint petition','One spouse files against the other'],
['You must have lived separately for one year or more','You must prove at least one legal ground'],
['No blame has to be proved','Evidence and cross-examination are usually needed'],
['Money, custody and pending cases are settled first','The court decides whatever is not settled'],
['Second motion comes 6 to 18 months after filing, unless the six months are waived','No fixed end date; often takes years']]),
h2('How to file for divorce in Pune, step by step'),
ol('<strong>Check the one-year rule.</strong> A court cannot normally entertain a divorce petition until one year after the marriage. Section 14 allows an earlier petition only with the court’s permission, for exceptional hardship or exceptional depravity.',
'<strong>Check that a Pune court can hear it.</strong> See the list below.',
'<strong>Choose the route:</strong> mutual consent or contested.',
'<strong>Collect documents</strong> and write a dated list of the main events.',
'<strong>Draft the petition.</strong> It states the facts, the ground and what you are asking for. It must also say that there is no collusion between the spouses, and it is verified by the person filing it (Section 20).',
'<strong>File it in the Family Court</strong> with the court fee, affidavits and copies.',
'<strong>Attend the first dates.</strong> In a contested case, the court issues notice to the other spouse. In a mutual case, both spouses confirm their consent.',
'<strong>Ask for interim orders if needed,</strong> such as monthly maintenance or time with the children while the case is pending.'),
h2('Which court can hear your divorce? (Section 19)','which-court'),
p('You can file in the court for any one of these places:'),
ul('where the marriage was solemnised;','where the other spouse lives when you file;','where the two of you last lived together;','where the wife is living, if the wife is the one filing; or','where you live, if the other spouse lives outside India or has not been heard of as alive for seven years or more.'),
p('Working in Pune is not on this list. Where a Family Court has been set up for an area, it hears these matters instead of the district court. If your address is in Pimpri-Chinchwad or a taluka outside the city, confirm which court covers it before you file.'),
h2('Mutual consent divorce in Pune (Section 13B)'),
p('Three things must be true: you have lived separately for one year or more, you have not been able to live together, and you both agree that the marriage should end.'),
ol('<strong>Settle the terms</strong> on maintenance, custody, property, stridhan and pending cases, and put them in writing.',
'<strong>File the joint petition,</strong> signed by both spouses.',
'<strong>First motion:</strong> the court records that both of you consent.',
'<strong>Waiting period:</strong> six months from the date of filing. The court can waive it in suitable cases.',
'<strong>Second motion:</strong> made within 18 months of filing. The court checks that both still consent.',
'<strong>Decree of divorce.</strong>'),
p('The full process, the petition contents and the waiver conditions are in our guide to the <a href="/mutual-consent-divorce-pune/">mutual divorce procedure in Pune</a>. There is also a <a href="/free-mutual-divorce-checklist/">mutual divorce checklist</a>.'),
h2('Contested divorce: when only one spouse wants it','contested'),
p('People often call this a one-sided divorce. One spouse can file without the other’s consent, but must prove a ground. The main grounds in Section 13(1) are:'),
ul('adultery;','cruelty, physical or mental;','desertion for a continuous period of at least two years just before filing;','conversion to another religion;','incurable unsoundness of mind, or a serious mental disorder of the kind described in the Act;','communicable venereal disease;','renouncing the world by entering a religious order; and','not being heard of as alive for seven years or more.'),
p('Either spouse can also file if they have not resumed living together for one year after a decree of judicial separation or restitution of conjugal rights (Section 13(1A)). A wife has some additional grounds under Section 13(2).'),
p(f'<strong>“The marriage has broken down” is not a ground on its own</strong> in the Family Court. The Supreme Court can dissolve a marriage for that reason under Article 142 of the Constitution, but it has said this is “not a matter of right” ({IK(37623680,"Shilpa Sailesh v. Varun Sreenivasan")}, 1 May 2023, para 33).'),
h3('Contested divorce process in the Family Court'),
ol('<strong>Petition filed</strong> with the facts and the ground.','<strong>Notice</strong> served on the other spouse.','<strong>Reply</strong> (written statement) filed by the other spouse.','<strong>Settlement effort.</strong> The Family Court must first try to help the parties settle where that is possible (Section 9, Family Courts Act). Many couples change to mutual consent at this stage.','<strong>Evidence:</strong> affidavits, documents, witnesses and cross-examination.','<strong>Final arguments and judgment.</strong>'),
h2('How long does a divorce take in Pune?'),
tbl(['Type','Time'],[
['Mutual consent','The law sets six months from filing before the second motion, unless waived. In practice, often 6 to 18 months.'],
['Contested','The Act says the court should try to finish the trial within six months of service of notice (Section 21B). In practice, contested cases often take 2 to 5 years.']]),
p('The practical ranges are estimates, not promises. Delay in serving notice, disputes over custody or maintenance, and the court’s workload all add time.'),
h2('Documents required for divorce'),
ul('Marriage certificate, if registered; otherwise the wedding invitation and photographs','Identity and address proof of both spouses, as far as you have them','Proof of where you last lived together','Proof of separate residence, such as a rent agreement or bills','Income proof: salary slips, income tax returns and bank statements','Children’s birth certificates and school records','For a contested case: messages, emails, medical papers, complaints and names of witnesses','Copies of any other case between you, such as a 498A, domestic violence or maintenance case'),
p('If you do not have every paper, you can still take advice first. Do not alter messages or delete anything from your phone; keep the originals.'),
h2('Maintenance and child custody during the case'),
ul('<strong>Interim maintenance (Section 24):</strong> either spouse can ask for monthly support and case expenses if their own income is not enough.',
'<strong>Permanent alimony (Section 25):</strong> either spouse can apply when the decree is passed or later.',
'<strong>Section 144 BNSS (old Section 125 CrPC):</strong> this is for a wife, children and parents. A husband cannot claim under it.',
f'<strong>Income disclosure:</strong> both sides must file an affidavit of assets and liabilities in maintenance proceedings ({IK(117541087,"Rajnesh v. Neha")}, Supreme Court, 4 November 2020).',
'<strong>Children (Section 26):</strong> the court can make interim and final orders on custody, maintenance and education. See <a href="/child-custody-after-divorce-pune-family-court/">how the Pune Family Court decides custody</a>.'),
cta_en('Planning to file for divorce, or received a divorce notice?','Speak to Adv. Akash R. Chikate in Shivajinagar, Pune before you sign or file anything. Keep your marriage date and any court papers ready.','Hello, I need advice about a divorce matter in Pune.'),
h2('Frequently asked questions'),
h3('Can I get a divorce without my spouse’s consent?'),
p('Yes, through a contested petition under Section 13. You must prove a legal ground. If your spouse is properly served and does not appear, the court can go ahead without them, but you still have to prove your case.'),
h3('Can the six-month waiting period in a mutual divorce be waived?'),
p('Yes, in suitable cases. In <em>Amardeep Singh v. Harveen Kaur</em> (2017), the Supreme Court held that the period is directory, not mandatory. The court looks at how long you have lived apart, whether mediation has failed, whether all terms are genuinely settled, and whether waiting would only prolong the suffering. See <a href="/mutual-consent-divorce-pune/">the waiver conditions</a>.'),
h3('What if my spouse withdraws consent in a mutual divorce?'),
p('The mutual petition cannot succeed without the consent of both. You can try to settle again, or file a contested petition if you have a ground under Section 13.'),
h3('Can I file for divorce within one year of marriage?'),
p('Only with the court’s permission, in a case of exceptional hardship to you or exceptional depravity by the other spouse (Section 14).'),
h3('Do I need a lawyer in the Family Court?'),
p('You can appear in person. Under Section 13 of the Family Courts Act, a party cannot insist on being represented by a lawyer as a matter of right, so the court’s permission is needed. A lawyer can advise you, draft the petition and prepare the evidence.'),
h3('Who gets the matrimonial home after divorce?'),
p('It depends mainly on who owns it and what is agreed. Stridhan belongs to the wife. In a mutual divorce, the spouses settle property in the consent terms. Under the <a href="/practice-areas/498a-domestic-violence-defence/">Domestic Violence Act</a>, a wife also has a right to live in the shared household, even if she does not own it, and can be removed only by following the law.'),
h3('When can I remarry after a divorce?'),
p('When there is no right of appeal, or the time for appeal has ended without an appeal, or an appeal has been dismissed (Section 15). Check the position with your lawyer before fixing a date.'),
p('<strong>Related:</strong> <a href="/practice-areas/family-law-divorce/">family and divorce matters in Pune</a> · <a href="/marital-disputes-family-court-vs-criminal-court-india/">Family Court or criminal court?</a> · <a href="/section-85-bns-cruelty-ipc-498a/">Section 85 BNS (498A)</a> · <a href="/how-to-choose-family-lawyer-pune/">how to choose a family lawyer</a>'),
p('<em>Law checked on 24 December 2026 against the Hindu Marriage Act, 1955, the Family Courts Act, 1984 and the judgments linked above. This is general information, not advice on your case.</em>')])

H=get('posts',2919)
BH=IK(68963893,'Anna Waman Bhalerao v. State of Maharashtra')
hs='\n'.join(['<!-- akc-hc-section -->',h2('High Court se jamanat kitne din mein hoti hai? (हाई कोर्ट से जमानत का समय)','high-court-din'),
p('<strong>सीधा जवाब:</strong> कोई पक्की तारीख तय नहीं है। सुप्रीम कोर्ट ने कहा है कि जमानत और अग्रिम जमानत की अर्जी जहाँ तक हो सके दाखिल होने के दो महीने के अंदर तय होनी चाहिए। असल में कुछ हफ्ते भी लग सकते हैं और कई महीने भी।'),
tbl(['सुप्रीम कोर्ट ने क्या कहा','फैसला'],[
['जमानत अर्जी दो हफ्ते में और अग्रिम जमानत अर्जी छह हफ्ते में तय होनी चाहिए, कुछ अपवादों के साथ।','सतेंद्र कुमार अंतिल बनाम CBI, 2022'],
['हाई कोर्ट और निचली अदालतें जमानत और अग्रिम जमानत की अर्जी जल्दी तय करें, बेहतर हो कि दाखिल होने से दो महीने के अंदर। देरी खुद पक्षकार की वजह से हो तो यह लागू नहीं।',BH+', 12 सितंबर 2025, पैरा 18']]),
p('यह निर्देश है, गारंटी नहीं। दो महीने पूरे होने पर जमानत अपने आप नहीं मिलती। इसी फैसले वाले मामले में बॉम्बे हाई कोर्ट में 2019 की अग्रिम जमानत अर्जी जुलाई 2025 में तय हुई थी, हालाँकि तब तक अंतरिम सुरक्षा मिली हुई थी।'),
h3('हाई कोर्ट में अर्जी के बाद क्या होता है'),
ol('<strong>अर्जी दाखिल:</strong> सेशन्स कोर्ट का खारिज आदेश, FIR और चार्जशीट (अगर हो) साथ लगती है।','<strong>कमी (objection) हटाना:</strong> कागज़ अधूरे हों तो अर्जी बोर्ड पर आने में देर होती है।','<strong>पहली तारीख:</strong> कोर्ट अक्सर सरकारी वकील से जवाब और पुलिस के कागज़ मांगता है।','<strong>बहस और आदेश:</strong> कोर्ट जमानत देता है या खारिज करता है।','<strong>रिहाई:</strong> आदेश के बाद बॉन्ड और ज़मानत की प्रक्रिया निचली अदालत और जेल में पूरी होती है।'),
h3('देरी कम करने के लिए परिवार क्या कर सकता है'),
ul('सेशन्स कोर्ट के आदेश की प्रमाणित कॉपी उसी दिन मांगें।','FIR, रिमांड के कागज़ और चार्जशीट एक साथ तैयार रखें।','बीमारी, परीक्षा या लंबी हिरासत जैसी जल्दी की वजह हो तो उसके कागज़ दें, ताकि जल्दी सुनवाई की मांग हो सके।','गिरफ्तारी का डर हो तो अंतरिम सुरक्षा की मांग के बारे में पूछें।'),
p('अंग्रेज़ी में पूरी जानकारी: <a href="/bombay-high-court-lawyer-pune/">बॉम्बे हाई कोर्ट के मामले</a> और <a href="/practice-areas/anticipatory-bail/#high-court">हाई कोर्ट में अग्रिम जमानत</a>।'),
'<!-- /akc-hc-section -->',''])
m=re.search(r'<h2[^>]*>[^<]*खर्च: बेल बॉन्ड',H); assert m and len(re.findall('खर्च: बेल बॉन्ड',H))==1
H=H[:m.start()]+hs+H[m.start():]
a='<strong>हाई कोर्ट:</strong> मामला सूची में लगने पर निर्भर है; इसमें हफ्तों से लेकर महीनों तक लग सकते हैं। देखें: '
H=rep(H,a,a.replace('देखें: ','<a href="#high-court-din">हाई कोर्ट का समय विस्तार से</a>। यह भी देखें: '))
a='बॉन्ड और ज़मानत कोर्ट के आदेश के अनुसार कोर्ट में दी जाती है।'
assert H.count(a)>=1
i=H.find(a)+len(a); H=H[:i]+' हाई कोर्ट के लिए देखें: <a href="#high-court-din">हाई कोर्ट से जमानत कितने दिन में</a>।'+H[i:]

M=get('pages',2814)
row=f'<tr><td>High Courts should decide bail and anticipatory bail applications quickly, preferably within two months of filing. This is a direction, not automatic bail.</td><td>{BH}, Supreme Court, 12 September 2025, para 18<br><a href="/practice-areas/anticipatory-bail/#high-court">ABA in the High Court</a></td></tr>\n'
a='<tr><td>In an SC/ST Act case, an order refusing'; M=rep(M,a,row+a)
if __name__=='__main__':
    j=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',open('d37623680.html',errors='ignore').read())); assert 'not a matter of right' in j
    links=set(re.findall(r'href="(/[^"#]*)',D+hs)); json.dump(sorted(links),open('links.json','w'))
    print(len(re.sub('<[^>]+>',' ',D).split()),'words')
    if 'go' in sys.argv:
        api('/wp-json/wp/v2/posts/2591',{'content':D,'meta':{'rank_math_title':'How to File for Divorce in Pune: Procedure, Court, Documents','rank_math_description':'Divorce procedure in Pune step by step: mutual consent or contested, which court, grounds, documents, time, maintenance and what to do if your spouse refuses.'}})
        api('/wp-json/wp/v2/posts/2919',{'content':H}); api('/wp-json/wp/v2/pages/2814',{'content':M}); print('published')
