import sys; sys.path[:0]=['../p26','../p32']
from common import cta_en
IK='https://indiankanoon.org/doc/'
J=lambda i,t:f'<a href="{IK}{i}/" target="_blank" rel="noopener">{t}</a>'
tbl=lambda head,rows:'<div style="overflow-x:auto;"><table>\n<thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead>\n<tbody>\n'+'\n'.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'\n</tbody></table></div>'
ul=lambda *x:'<ul>\n'+'\n'.join(f'<li>{i}</li>' for i in x)+'\n</ul>'
ol=lambda *x:'<ol>\n'+'\n'.join(f'<li>{i}</li>' for i in x)+'\n</ol>'
p=lambda t:f'<p>{t}</p>'
SC='/practice-areas/sc-st-atrocities-act-defence/#high-court-appeal'
RASAL=J(18871123,'<em>Mohammed Rasal C. v. State of Kerala</em>')
KIRAN=J(23098390,'<em>Kiran v. Rajkumar Jivraj Jain</em>'); PRC=J(31336209,'<em>Prathvi Raj Chauhan v. Union of India</em>')
S14A=J(162493942,'Section 14A')
NOTE=p('<em>This High Court section was added on 23 December 2026. Orders and sections were checked against published texts on that date.</em>')
ABA='\n'.join(['<!-- akc-hc-section -->','<h2 id="high-court">Anticipatory bail (ABA) in the Bombay High Court</h2>',
p('<strong>In short:</strong> The Bombay High Court can grant anticipatory bail under Section 482 BNSS. In most cases you must first apply to the Sessions Court. If it refuses, you file a fresh Anticipatory Bail Application (ABA) in the High Court. A case under the SC/ST Act is different: there, the refusal is challenged by an <a href="'+SC+'">appeal under Section 14A</a>.'),
'<h3 id="high-court-direct">Can I file ABA directly in the High Court?</h3>',
p('The law gives both courts the power, but going straight to the High Court is discouraged. In '+RASAL+' (order of 8 September 2025), the Supreme Court said that a person should not be encouraged to by-pass the Sessions Court. It added that the High Court may take up a direct application “in special/extra-ordinary circumstances”, for recorded reasons.'),
p('The wider question went to a three-judge bench, which '+J(12394529,'reserved its judgment on 7 October 2026')+'. The rule may be clarified when that judgment comes, so check the position on the day you file.'),
p('The Bombay High Court follows the same approach. On 24 August 2026, in '+J(44608119,'ABA No. 1547 of 2026')+', the applicants had come directly. The court sent them to the Sessions Court and gave them 10 days’ protection from arrest so that they could apply there. That protection depended on the facts, including that they had no criminal record.'),
'<h3 id="high-court-after-refusal">ABA refused by the Pune Sessions Court: the next steps</h3>',
ol('<strong>Get the order the same day.</strong> Apply for a certified copy and keep the uploaded copy ready.','<strong>List the reasons for refusal.</strong> The High Court application must answer each one: your role, custodial interrogation, recovery, criminal record or risk of absconding.','<strong>File a fresh ABA.</strong> It is a new application under Section 482, not an appeal. It must disclose the Sessions Court refusal and any earlier application.','<strong>Ask for interim protection.</strong> Until a court grants protection, filing by itself does not stop an arrest.','<strong>Co-operate if protected.</strong> Attend the police station on the dates fixed and keep proof of attendance.'),
'<h3>What is filed in the High Court?</h3>',
tbl(['Your position','What is usually filed'],[
['Sessions Court refused ABA','Fresh ABA under Section 482 BNSS'],
['SC/ST Act case, Special Court refused ABA','<a href="'+SC+'">Criminal appeal under Section 14A of the SC/ST Act</a>'],
['Already arrested','<a href="/bail-rejected-sessions-court-pune-what-next/">Regular bail under Section 483 BNSS</a>'],
['The FIR itself shows no offence','<a href="/practice-areas/fir-quashing/">Quashing petition</a>, sometimes along with protection from arrest'],
['The other side got ABA wrongly','<a href="/cancellation-of-bail-section-483-bnss/">Application to cancel it</a>'],
['MCOCA, UAPA or the offences listed in Section 482(4)','ABA is barred by law. See “When anticipatory bail is not available” above.']]),
'<h3>Papers for a High Court ABA</h3>',
ul('FIR, notice under Section 35 BNSS, and any complaint.','The Sessions Court application, the police reply and the refusal order.','Proof of your version: messages, bank records, agreements, medical papers, travel or location records.','List of all criminal cases, with their present stage.','Identity, address, family and work details.','Proof that you answered police notices.'),
'<h3>If the High Court refuses ABA</h3>',
p('The next step is a special leave petition in the Supreme Court. It is not a second chance on the same points: the Supreme Court looks for a serious error. If you are arrested before that, apply for regular bail.'),
cta_en('ABA refused by the Sessions Court?','Send the refusal order and the FIR on WhatsApp. Advocate Akash R. Chikate will read the reasons and tell you what must be answered in the Bombay High Court.','Hello Advocate Akash, my anticipatory bail was refused by the Sessions Court. I need advice on a Bombay High Court ABA.'),
NOTE,'<!-- /akc-hc-section -->'])
SCST='\n'.join(['<!-- akc-hc-section -->','<h2 id="high-court-appeal">SC/ST Act: appeal to the Bombay High Court when anticipatory bail is refused</h2>',
p('<strong>In short:</strong> If the Special Court refuses anticipatory bail in an SC/ST Act case, the remedy is a criminal appeal to the High Court under Section 14A of the Act, not a fresh ABA. The time limit is 90 days. The appeal can succeed only if the FIR, read on its face, does not make out an offence under the Act.'),
'<h3>What Section 14A says</h3>',
tbl(['Point','Rule'],[
['Which orders','An appeal lies to the High Court against an order of the Special Court granting or refusing bail: '+S14A+'(2)'],
['Time limit','90 days from the order. The High Court can accept a later appeal if there was sufficient cause.'],
['Outer limit','The Act says that no appeal shall be entertained after 180 days. Do not wait.'],
['Who can appeal','The accused, if bail is refused. The complainant or the State, if bail is granted.']]),
'<h3>Does Section 14A cover anticipatory bail?</h3>',
p('Yes, according to the Bombay High Court. In '+J(9728506,'Criminal Appeal (St) No. 9087 of 2026')+' (2 November 2026), the complainant argued that Section 14A covers only regular bail. The court rejected this. It said that such a reading would lead to “an anomalous situation”, where an appeal would lie for regular bail but not for anticipatory bail.'),
'<h3>What if the Special Court says that the application is not maintainable?</h3>',
p('In a 2025 case from Loni Kalbhor Police Station, the Special Court in Pune rejected an anticipatory bail application as not maintainable. On 18 August 2026, in '+J(55009312,'Criminal Appeal (St) No. 24726 of 2025')+', the High Court set that order aside and sent the matter back to the Special Court to decide it afresh. So the first application still goes to the Special Court, and it should be decided there.'),
'<h3>When does the Section 18 bar not apply?</h3>',
p('Sections 18 and 18A bar anticipatory bail. In '+PRC+' (2020), the Supreme Court held that the bar does not apply if the complaint does not make out a prima facie case under the Act.'),
p('This opening is narrow. In '+KIRAN+' (1 September 2025), the Supreme Court cancelled anticipatory bail that the Bombay High Court had granted. It held that the contents of the FIR are decisive, and that the court cannot hold “a mini trial” or weigh the evidence at this stage.'),
'<h3>Points examined in the appeal</h3>',
ul('Does the FIR say that the accused is not a member of a Scheduled Caste or Scheduled Tribe, and that the complainant is?','What exact words or acts are attributed to <strong>you</strong>, and not to the group in general?','Did it happen at a place within public view? In <em>Kiran</em>, the space outside a house, visible to others, was enough.','Was the insult linked to caste, or is it a property, money or family dispute with no caste words?','Were you present at all?'),
p('Conduct also matters. On 29 October 2026, in '+J(80837417,'Criminal Appeal No. 418 of 2025')+', the Nagpur Bench dismissed an appeal and withdrew interim protection. The incident was near a bus stand, in public view, and the accused had absconded after their first application was refused.'),
'<h3>Steps after a refusal</h3>',
ol('Get the certified copy of the order and note the date for the 90 days.','File the criminal appeal with the FIR, the application, the reply and the order.','Make the complainant a party. The complainant has a right to be heard.','Ask for interim protection from arrest until the appeal is decided. It is not automatic.','If the FIR shows no offence at all, consider <a href="/practice-areas/fir-quashing/">quashing</a> as well.'),
p('For the ordinary rule in other cases, see <a href="/practice-areas/anticipatory-bail/#high-court">ABA in the Bombay High Court</a>.'),
cta_en('Anticipatory bail refused in an SC/ST Act case?','Send the FIR and the Special Court order on WhatsApp. Advocate Akash R. Chikate will read what is attributed to you and explain the Section 14A appeal.','Hello Advocate Akash, anticipatory bail was refused in an SC/ST Act case. I need advice on a Section 14A appeal.'),
NOTE,'<!-- /akc-hc-section -->'])
if __name__=='__main__':
    import re,html
    n=lambda s:re.sub(r'[^a-z0-9]+',' ',html.unescape(re.sub(r'<[^>]+>','',s)).lower()).strip()
    for nm,b in (('ABA',ABA),('SCST',SCST)):
        ids=re.findall(r'indiankanoon\.org/doc/(\d+)',b); T={i:n(open(f'd{i}.html',errors='ignore').read()) for i in ids}
        for q in re.findall(r'“([^”]+)”',b): print(nm,[i for i in T if n(q) in T[i]] or '***',q)
        print(nm,len(n(b).split()),'words',ids)
