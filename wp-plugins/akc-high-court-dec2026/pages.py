IK='https://indiankanoon.org/doc/'
def J(i,t): return f'<a href="{IK}{i}/" target="_blank" rel="noopener"><em>{t}</em></a>'
HC='/bombay-high-court-lawyer-pune/'
SAKIRI=J(1836621,'Sakiri Vasu v. State of U.P.'); LALITA=J(10239019,'Lalita Kumari v. Govt. of U.P.')
SEHGAL=J(162551459,'Simran Singh Sehgal v. State of Maharashtra'); TEJ=J(184268381,'Tejaswini Gaud v. Shekhar Jagdish Prasad Tewari')
SENTHIL=J(93515504,'V. Senthil Balaji v. State'); KAMATH=J(1450722,'Hari Vishnu Kamath v. Syed Ahmad Ishaque')
PRAGA=J(1080534,'Praga Tools Corporation v. C.A. Imanual'); MYSORE=J(295084,'University of Mysore v. C.D. Govinda Rao')
CHHABI=J(34295630,'Radhey Shyam v. Chhabi Nath'); WHIRL=J(1885496,'Whirlpool Corporation v. Registrar of Trade Marks')
KAPOOR=J(166329624,'Amit Kapoor v. Ramesh Chander'); SHABANA=J(117240687,'Shaikh Shabana v. State of Maharashtra')
DCUNHA=J(116797797,'Swapnil Rajesh Dcunha v. State of Maharashtra'); ZALTE=J(12919021,'Santosh @ Raju Vishwanath Zalte v. State of Maharashtra')
MANDADE=J(165507849,'Amol Mahadev Mandade v. Additional Director General, Pune'); NARAYAN=J(59810861,'State of Gujarat v. Narayan'); PAWAR=J(22858551,'Sanjay Sahebrao @ Natha Pawar v. State of Maharashtra')
U={k:HC+k+'/' for k in ['criminal-writ-petition','writ-of-mandamus-police-directions','habeas-corpus-petition','criminal-revision','externment-tadipar-order-challenge','parole-furlough-rejected']}
def L(k,t): return f'<a href="{U[k]}">{t}</a>'
def tbl(head,rows):
    return '<div style="overflow-x:auto;"><table>\n<thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead>\n<tbody>\n'+'\n'.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'\n</tbody></table></div>'
def ul(*x): return '<ul>\n'+'\n'.join(f'<li>{i}</li>' for i in x)+'\n</ul>'
def ol(*x): return '<ol>\n'+'\n'.join(f'<li>{i}</li>' for i in x)+'\n</ol>'
def p(t): return f'<p>{t}</p>'
def h(t): return f'<h2>{t}</h2>'
def faq(*qa): return h('Frequently asked questions')+'\n'+'\n'.join(f'<h3>{q}</h3>\n<p>{a}</p>' for q,a in qa)

PAGES={}
PAGES['criminal-writ-petition']=dict(
 title='Criminal Writ Petition in the Bombay High Court: 5 Types of Writs Explained',
 seo='Criminal Writ Petition: 5 Types of Writs, Bombay High Court',
 desc='What is a criminal writ petition? The five types of writs under Article 226, how it differs from revision and quashing, and when the Bombay High Court refuses it.',
 kw='criminal writ petition, types of writs, criminal writ petition in high court',
 cta=('Not sure which petition fits?','Send the order or complaint on WhatsApp. Advocate Akash R. Chikate will read it and tell you whether a writ, a quashing petition, a revision or a lower court application is the right course.','Hello Advocate Akash, I read your criminal writ petition page. I need advice on a High Court matter.'),
 parts=[
 p('<strong>In short:</strong> A criminal writ petition asks the Bombay High Court to use its constitutional power to correct an illegal act of the police, the State or a lower court. The power comes from Article 226 (writs, orders and directions) and Article 227 (supervision of lower courts). Common examples are a petition against illegal detention, an externment order, a refusal of parole, or an order of a criminal court that has caused serious injustice. If the law gives another effective remedy, the High Court will usually expect you to use that first.'),
 h('What Articles 226 and 227 say'),
 p('<a href="https://indiankanoon.org/doc/1712542/" target="_blank" rel="noopener">Article 226</a> gives every High Court power to issue “directions, orders or writs” to any person or authority, including a Government, to enforce fundamental rights “and for any other purpose”. It names five writs. <a href="https://indiankanoon.org/doc/1331149/" target="_blank" rel="noopener">Article 227</a> gives the High Court superintendence over the courts and tribunals in its territory.'),
 h('What are the five types of writs?'),
 tbl(['Writ','What it asks for','Example in a criminal matter'],[
  ['<strong>Habeas corpus</strong>','Release of a person who is illegally detained','Detention without a valid order; a preventive detention order that breaks the law. See '+L('habeas-corpus-petition','habeas corpus petitions')+'.'],
  ['<strong>Mandamus</strong>','A direction to a public authority to perform a legal duty','A direction to the police or a department to decide or act as the law requires. See '+L('writ-of-mandamus-police-directions','mandamus and police directions')+'.'],
  ['<strong>Certiorari</strong>','Quashing of an order already passed without jurisdiction, against natural justice, or with an error apparent on the record','Setting aside an order of an authority, such as an externment order'],
  ['<strong>Prohibition</strong>','Stopping a proceeding that is still going on without jurisdiction','Stopping an authority from continuing a case that it has no power to hear'],
  ['<strong>Quo warranto</strong>','Asking by what authority a person holds a public office','Rare in criminal practice. It concerns public appointments, not the guilt of an accused.']]),
 p('The difference between certiorari and prohibition is timing. In '+KAMATH+' (1954), the Supreme Court explained that prohibition lies while the proceedings are pending, and certiorari lies after they have ended in a final decision. For quo warranto, '+MYSORE+' (1963) requires the petitioner to show that the office is a public office and that it is held without legal authority.'),
 p('You do not lose a case only because the wrong writ was named. Article 226 also speaks of “directions” and “orders”, and petitions usually ask for the named writ “or any other appropriate writ, order or direction”.'),
 h('Article 226 or Article 227?'),
 p('Article 226 is mainly used against the police, the State and other authorities. Article 227 is used to supervise courts and tribunals. In '+CHHABI+' (2015), the Supreme Court held that judicial orders of civil courts are not open to a writ under Article 226, and that the power under Article 227 is distinct. The same judgment records that, under Article 227, orders of civil and criminal courts can be examined only in very exceptional cases of manifest miscarriage of justice.'),
 h('When the High Court will not entertain a writ'),
 p('The most common objection is that another remedy is available. The Supreme Court put it this way in '+SAKIRI+' (2007): “alternative remedy is not an absolute bar to a writ petition, but it is equally well settled that if there is an alternative remedy the High Court should not ordinarily interfere”.'),
 p(WHIRL+' (1998) lists situations where a writ may still be heard: enforcement of a fundamental right, a breach of natural justice, proceedings wholly without jurisdiction, or a challenge to the validity of an Act.'),
 h('Criminal writ, revision or quashing: which one do you need?'),
 tbl(['Your problem','Usual course'],[
  ['False FIR or case to be cancelled','<a href="/practice-areas/fir-quashing/">Quashing under Section 528 BNSS</a>, filed as a criminal writ petition or a criminal application'],
  ['Bail refused by the Sessions Court','<a href="/bail-rejected-sessions-court-pune-what-next/">Bail application in the High Court</a>, not a writ'],
  ['Police will not register an FIR','Superintendent of Police, then the Magistrate. See '+L('writ-of-mandamus-police-directions','directions to the police')+'.'],
  ['Order of a Magistrate or Sessions Court is wrong',L('criminal-revision','Criminal revision')+', if the order can be revised'],
  ['Conviction','<a href="/practice-areas/criminal-appeals-suspension-of-sentence/">Appeal and suspension of sentence</a>'],
  ['Detention order under the MPDA Act','<a href="/mpda-detention-pune-habeas-corpus/">Writ petition against the detention order</a>'],
  ['Externment (tadipar) order','Appeal within 30 days, then a writ. See '+L('externment-tadipar-order-challenge','externment orders')+'.'],
  ['Parole or furlough refused',L('parole-furlough-rejected','Criminal writ petition after refusal')]]),
 h('Papers to keep ready'),
 ul('The order you want to challenge, with the date you received it.','The FIR, notice or complaint, if there is one.','Your applications and representations to the authority, with proof of delivery.','Any appeal or lower court order already passed.','Identity and address proof of the petitioner.','A dated list of events, on one page.'),
 p('Disclose earlier petitions and all important facts. Hiding a fact can lead to dismissal with costs.'),
 faq(('Can a writ petition be criminal?','Yes. The Bombay High Court registers a writ petition arising from a criminal matter as a “Criminal Writ Petition”. The power still comes from Articles 226 and 227.'),
  ('Can I file a writ petition directly in the Bombay High Court?','Yes, Article 226 allows it. But if the law gives another effective remedy, such as an application to the Magistrate, the court may ask you to use that first.'),
  ('Is a writ petition the same as a quashing petition?','No. Quashing asks the High Court to end an FIR or case, mainly under Section 528 BNSS. In the Bombay High Court a quashing petition can be filed as a criminal writ petition or a criminal application, so the two names often appear together.'),
  ('Is there a time limit for a writ petition?','Article 226 does not fix one. Unexplained delay can still go against you, so act soon after the order is received.'),
  ('Where is a writ from Pune heard?','At the principal seat of the Bombay High Court in Mumbai. There is no bench at Pune.'))])

PAGES['writ-of-mandamus-police-directions']=dict(
 title='Writ of Mandamus: Meaning, Examples and High Court Directions to the Police',
 seo='Writ of Mandamus: Meaning, Examples, Directions to Police',
 desc='Writ of mandamus meaning with examples, and what to do if the police refuse to register an FIR: Superintendent, Magistrate under Section 175(3) BNSS, High Court.',
 kw='writ of mandamus, writ of mandamus meaning, writ of mandamus against police fir',
 cta=('Police not acting on your complaint?','Send your complaint and the police acknowledgement on WhatsApp. Advocate Akash R. Chikate will tell you which step comes next, before you spend time on a High Court petition.','Hello Advocate Akash, I read your page on directions to the police. The police have not acted on my complaint.'),
 parts=[
 p('<strong>In short:</strong> A writ of mandamus is an order directing a public authority to perform a legal duty. People often call it a writ for directions or a “directive writ”. You must show that you have a legal right and that the authority has a legal duty towards you. If the police refuse to register an FIR, the normal course is not a writ. It is an application to the Superintendent of Police and then to the Magistrate under Section 175(3) BNSS. The High Court steps in directly only in exceptional cases.'),
 h('On what grounds can a writ of mandamus be issued?'),
 p('In '+PRAGA+' (1969), the Supreme Court said that a mandamus lies “to secure the performance of a public or statutory duty in the performance of which the one who applies for it has a sufficient legal interest”. In practice, a petition should show four things:'),
 ol('A law that places a duty on the authority.','Your own right or interest in that duty.','That you asked the authority to act, in writing, and it refused or did nothing.','That no other effective remedy is open to you, or why it will not work in your case.'),
 p('A mandamus is not meant for a private dispute between two people or for enforcing a private contract.'),
 h('What can you do if the police refuse to register an FIR?'),
 p('The duty of the police is clear. In '+LALITA+' (2013), a Constitution Bench held that registration of an FIR is mandatory under Section 154 CrPC (now Section 173 BNSS) if the information discloses a cognizable offence. The court also allowed a limited preliminary inquiry in some kinds of cases.'),
 p('The remedy, however, starts below the High Court:'),
 ol('<strong>Written complaint</strong> to the police station. Keep a copy with an acknowledgement.',
    '<strong>Superintendent of Police.</strong> Section 173(4) BNSS allows you to send the substance of the information in writing. In Pune city, this means the office of the Commissioner or the concerned Deputy Commissioner.',
    '<strong>Magistrate.</strong> If that fails, apply under Section 175(3) BNSS, with an affidavit. The Magistrate can order an investigation.'),
 p('The Bombay High Court applied this rule recently. In '+SEHGAL+' (20 September 2025), the petitioner asked for a mandamus to register an FIR. The court held that “the proper course is to invoke the remedy under Section 175(3) of BNSS before the learned Magistrate”. It found nothing exceptional to by-pass that remedy and dismissed the petition, leaving the petitioner free to go to the Magistrate. The Supreme Court had taken the same view in '+SAKIRI+' (2007).'),
 p('Read more: <a href="/private-complaint-section-200-crpc-section-223-bnss-pune/">private complaint before a Magistrate</a>.'),
 h('Writ of mandamus examples in police matters'),
 tbl(['Direction sought','What to know first'],[
  ['Register an FIR','Go to the Superintendent of Police and the Magistrate first. A direct writ needs exceptional facts.'],
  ['Proper investigation','The Magistrate can also ensure a proper investigation (<em>Sakiri Vasu</em>).'],
  ['Transfer of investigation to the CID or CBI','<em>Sakiri Vasu</em> says the High Court can order a CBI investigation, but only in rare and exceptional cases. You cannot insist on an agency of your choice.'],
  ['Police protection','Apply to the police first and explain the threat with dates and proof. In <em>Simran Singh Sehgal</em>, the court asked if the petitioner would pay the protection charges. He would not, and the request was not considered.'],
  ['Decision on a pending application','A useful request where an authority has a duty to decide and is silent. Attach the application and proof of delivery.'],
  ['Return of a passport or removal of a look-out circular','See <a href="/look-out-circular-loc-travel-abroad-pending-case-pune/">look-out circular and travel abroad</a>.']]),
 h('Papers to keep ready'),
 ul('Your complaint and the police acknowledgement.','Your letter to the Superintendent or Commissioner, with proof of delivery.','The Magistrate’s order, if you have applied there.','Evidence of the offence or threat: messages, photographs, medical papers, CCTV requests.','A dated list of every visit and call to the police station.'),
 faq(('Can the High Court order the police to register my FIR?','It has the power, but it normally sends the person to the Magistrate under Section 175(3) BNSS first. A direct petition needs exceptional reasons.'),
  ('What is a “directive writ”?','It is a common name, not a legal one. It usually means a writ of mandamus or a petition for directions under Article 226.'),
  ('Can I get a mandamus against a private person or company?','Usually no. The duty must be public or statutory. <em>Praga Tools</em> says private disputes cannot be settled by mandamus.'),
  ('Will a failed writ harm my application to the Magistrate?','It depends on the order. In <em>Simran Singh Sehgal</em>, the court said that filing the petition would not be held against the petitioner. Ask for such liberty in the order.'))])

PAGES['habeas-corpus-petition']=dict(
 title='Habeas Corpus Petition in the High Court: Meaning, Who Can File and When It Fails',
 seo='Habeas Corpus Petition: Meaning, Who Can File, High Court',
 desc='What a habeas corpus petition is, who can file it in the Bombay High Court, and when it works: illegal detention, preventive detention, missing person, child custody.',
 kw='habeas corpus petition, what is habeas corpus petition, habeas corpus petition in high court',
 cta=('Is someone being held illegally?','Call now. Keep ready the name of the person, the time they were taken, and the police station. Advocate Akash R. Chikate will explain the quickest lawful step.','Hello Advocate Akash, I read your habeas corpus page. I need urgent help about a person in detention.'),
 parts=[
 p('<strong>In short:</strong> Habeas corpus is a petition asking the High Court to have a detained person brought before it and released if the detention is illegal. It can be used for detention without a valid order, some preventive detention orders, a person held by private persons, and some child custody cases. It is usually <strong>not</strong> the right remedy once a Magistrate has passed a reasoned remand order. In that case the course is bail or a challenge to the remand order.'),
 h('If the police have picked someone up today'),
 ol('Note the time, place and police station, and the names of the officers if you know them.','Ask the station for the arrest details and the grounds of arrest.','An arrested person must be produced before a Magistrate within 24 hours, not counting travel time (Article 22(2) of the Constitution and Section 58 BNSS).','If the person is produced and remanded, the next step is normally <a href="/practice-areas/bail-application/">bail</a>. If the police deny the custody or 24 hours pass without production, speak to a lawyer at once about habeas corpus.'),
 p('See also <a href="/practice-areas/police-custody-remand/">police custody and remand</a>.'),
 h('When can a habeas corpus petition be filed?'),
 tbl(['Situation','What the court looks at'],[
  ['Police detention without arrest papers or production','Whether there is any legal authority for the detention'],
  ['Preventive detention (MPDA and similar laws)','The grounds, the delay and the procedure. See <a href="/mpda-detention-pune-habeas-corpus/">MPDA detention</a>.'],
  ['Adult held by family or others','What the person says to the court. An adult who is living somewhere freely is not detained.'],
  ['Child kept by a parent or relative','Whether that custody is without legal authority, and the welfare of the child'],
  ['Missing person','Whether there is material to show illegal detention. If not, a missing person complaint and police investigation come first.']]),
 h('Can habeas corpus be filed after a remand order?'),
 p('In '+SENTHIL+' (2023), the Supreme Court said: “A writ of Habeas Corpus shall only be issued when the detention is illegal.” It explained that, as a rule, a judicial order of remand cannot be challenged by habeas corpus. A petition may be entertained when mandatory provisions were not followed and there was a total non-application of mind, and the remand order must be specifically challenged.'),
 h('Child custody and habeas corpus'),
 p('In '+TEJ+' (2019), a case from Maharashtra, the Supreme Court held that in child custody matters the writ is available where a minor is detained by a person who is not entitled to legal custody. The court also said that “the ordinary remedy lies only under the Hindu Minority and Guardianship Act or the Guardians and Wards Act as the case may be”. The welfare of the child is what matters most. If facts need detailed evidence, the Family Court is usually the right place. See <a href="/child-custody-after-divorce-pune-family-court/">child custody in the Pune Family Court</a>.'),
 h('Tell the court everything'),
 p('In '+SHABANA+' (28 June 2021), a mother claimed that her adult son was illegally detained by a woman and her family. He told the court that he was not detained, and it came out that the woman was his wife. The Bombay High Court (Aurangabad Bench) ordered the mother to pay costs of Rs. 50,000 for suppressing facts. Family disputes, earlier cases and past messages must be disclosed in the petition.'),
 h('Papers to keep ready'),
 ul('Identity proof of the petitioner and of the detained or missing person.','Any notice, arrest memo, remand order or detention order.','The missing person complaint, if made.','Messages, call records, photographs or CCTV that show where the person is.','For a child: birth certificate and any custody or divorce order.'),
 faq(('Who can file a habeas corpus petition?','The detained person, or someone on their behalf such as a parent, spouse or friend.'),
  ('Can habeas corpus be used instead of bail?','Usually no. After a valid remand order, bail is the normal remedy.'),
  ('Can I use it to bring back my adult daughter or son?','Only if they are held against their will. The court will ask the person directly, and an adult is free to decide where to live.'),
  ('How fast is it heard?','Such petitions are treated as urgent and can be mentioned for early listing. No fixed time can be promised.'))])

PAGES['criminal-revision']=dict(
 title='Criminal Revision Under BNSS: Section 438 to 442, Grounds and Time Limit',
 seo='Criminal Revision Under BNSS: Section 438, Grounds, Time Limit',
 desc='Criminal revision under Section 438 BNSS (old Section 397 CrPC): grounds, 90-day time limit, interlocutory orders, and Sessions Court or High Court.',
 kw='criminal revision under bnss, section 438 bnss, criminal revision petition',
 cta=('Is there an order you want to challenge?','Send a copy of the order on WhatsApp. Advocate Akash R. Chikate will check the date, whether a revision lies, and which court to approach.','Hello Advocate Akash, I read your criminal revision page. I want to challenge a court order.'),
 parts=[
 p('<strong>In short:</strong> A criminal revision asks a higher court to check whether an order of a lower criminal court is correct, legal and proper. It is filed under Section 438 BNSS (old Section 397 CrPC) in the Sessions Court or the High Court. You get only one chance: after choosing one court, you cannot file a second revision in the other. A revision does not lie against an interlocutory order. The time limit is 90 days from the order.'),
 h('Sections 438 to 442 BNSS and the old CrPC sections'),
 tbl(['Point','BNSS','Old CrPC'],[
  ['Power to call for the record and check correctness, legality or propriety','Section 438(1)','Section 397(1)'],
  ['No revision against an interlocutory order','Section 438(2)','Section 397(2)'],
  ['Only one application, to the High Court or the Sessions Judge','Section 438(3)','Section 397(3)'],
  ['Sessions Judge’s powers; the decision is final for the person who applied','Section 440','Section 399'],
  ['High Court’s powers of revision','Section 442','Section 401']]),
 p('Section 442 also sets limits. No order can be made against an accused without a hearing. The High Court cannot turn an acquittal into a conviction in revision. If an appeal was available and was not filed, a revision by that party is not entertained, though the court can treat it as an appeal in a proper case.'),
 h('When can a criminal revision be filed?'),
 ul('Refusal of <a href="/discharge-application-criminal-case-india/">discharge</a>, or an order framing charge.','An appeal decided by the Sessions Court against a conviction by a Magistrate.','A maintenance order passed by a criminal court.','An order issuing process on a complaint. Whether revision, quashing or both should be considered depends on the case.'),
 p('Routine orders, such as adjournments or summoning of witnesses, are generally treated as interlocutory. Whether an order is interlocutory is often argued, so check this first.'),
 h('What are the grounds for criminal revision?'),
 p('A revision is not a second trial. In '+KAPOOR+' (2012), the Supreme Court said the power can be used where “the decisions under challenge are grossly erroneous, there is no compliance with the provisions of law, the finding recorded is based on no evidence, material evidence is ignored or judicial discretion is exercised arbitrarily or perversely”. The court added that these are only examples. A different view of the same evidence is normally not enough.'),
 h('Sessions Court or High Court?'),
 p('Both have the power against a Magistrate’s order. The Sessions Court is closer for a Pune matter. But if you go there and lose, Section 440(3) makes that decision final for you, and you cannot file another revision in the High Court. A petition under Section 528 BNSS or Article 227 may be possible, but it is not a second revision and is allowed only in a strong case. An order of the Sessions Court itself is taken to the High Court.'),
 h('Difference between criminal appeal, revision, quashing and writ'),
 tbl(['Remedy','Used for'],[
  ['Appeal','A conviction or another order for which the law gives an appeal. Facts and law are both considered. See <a href="/practice-areas/criminal-appeals-suspension-of-sentence/">criminal appeals</a>.'],
  ['Revision','An order with a serious legal or jurisdictional error, where no appeal lies'],
  ['Section 528 BNSS','Preventing abuse of the court process, including <a href="/practice-areas/fir-quashing/">FIR quashing</a>'],
  [L('criminal-writ-petition','Writ petition'),'Illegal action by the State or police, or supervision under Article 227']]),
 h('Criminal revision time limit and papers'),
 p('Article 131 of the Limitation Act, 1963 gives 90 days. A late revision needs an application explaining the delay. Collect these early:'),
 ul('Certified copy of the order.','The application, reply and earlier orders in the same case.','FIR, complaint and chargesheet.','The deposition or documents the lower court ignored, if that is your ground.'),
 faq(('Under which section of BNSS is a criminal revision filed?','Section 438 BNSS. Sections 440 and 442 give the powers of the Sessions Judge and the High Court.'),
  ('What is the time limit for a criminal revision?','90 days from the date of the order, under Article 131 of the Limitation Act, 1963. The court can excuse delay for sufficient cause.'),
  ('Can I file a revision in both courts?','No. Section 438(3) BNSS allows only one application by the same person.'),
  ('Can a revision be filed against a bail order?','Orders on bail are generally treated as interlocutory, so a revision is not the usual course. If bail is refused, a fresh application is made to the higher court. If bail was wrongly granted, see <a href="/cancellation-of-bail-section-483-bnss/">cancellation of bail</a>.'),
  ('Can the High Court convict a person who was acquitted?','Not in revision. Section 442(3) BNSS bars converting an acquittal into a conviction. The court may order a retrial or rehearing in a suitable case.'))])

PAGES['externment-tadipar-order-challenge']=dict(
 title='Tadipar Meaning: Externment Order in Maharashtra, Appeal and High Court Writ',
 seo='Tadipar Meaning: Externment Order, Appeal, High Court Writ',
 desc='Tadipar (तडीपार) means externment: an order to leave an area for up to two years. How to answer the notice, appeal in 30 days, and go to the Bombay High Court.',
 kw='tadipar meaning, externment order, externment meaning',
 cta=('Received a tadipar notice or order?','Send the notice or order on WhatsApp the same day. Advocate Akash R. Chikate will check the reply date and the 30-day appeal period.','Hello Advocate Akash, I read your externment page. I have received a tadipar notice or order.'),
 parts=[
 p('<strong>Tadipar (तडीपार) means externment.</strong> It is a written order that makes a person leave a city or district and stay out for a fixed time, up to two years. It is passed under Sections 55, 56, 57 or 57A of the Maharashtra Police Act, 1951. You have a right to reply before the order. After the order, you can appeal within 30 days under Section 60. If the appeal fails, the order can be challenged by a criminal writ petition in the Bombay High Court.'),
 h('Tadipar meaning in law: English, Hindi and Marathi'),
 tbl(['Language','Word','Meaning'],[
  ['English','Externment','Being ordered to leave an area and not return for a fixed period'],
  ['Marathi','तडीपार','एखाद्या व्यक्तीला ठराविक काळासाठी शहर किंवा जिल्ह्याबाहेर राहण्याचा आदेश'],
  ['Hindi','तड़ीपार','किसी व्यक्ति को तय समय के लिए शहर या जिले से बाहर रहने का आदेश']]),
 p('Tadipar is not a conviction and it is not a jail sentence. In '+DCUNHA+', the Bombay High Court explained that the object of externment is “not to penalize the externee, but to distance him from the surroundings which prove helpful for commission of the offences”. A tadipar person is also not a “fugitive”: a fugitive is running from the law, while an externed person is obeying an order to stay outside an area.'),
 h('What to do after a tadipar notice or order'),
 tbl(['Stage','What you can do'],[
  ['<strong>Show-cause notice</strong> (Section 59)','You must be told in writing the general nature of the allegations and given a reasonable chance to explain. You can apply to examine witnesses and appear through an advocate. Do not ignore the notice.'],
  ['<strong>Externment order</strong>','Obey it while it is in force. Note the date and get a certified copy.'],
  ['<strong>Appeal</strong> (Section 60)','File within 30 days of the order, to the State Government or the officer it has specified. Time taken to get the certified copy is excluded. The order stays in force during the appeal unless the authority directs otherwise, so ask for interim relief.'],
  ['<strong>Writ petition</strong>','If the appeal is dismissed, both orders can be challenged in the High Court under Article 226.']]),
 h('When can the police extern a person? Section 56'),
 p('Section 56 is the provision used most often against an individual. The officer must have material to show either that the person’s movements or acts cause alarm, danger or harm, or that there are reasonable grounds to believe that the person is engaged or about to be engaged in certain offences. For the second ground, the officer must also form the opinion that witnesses are not willing to come forward because they fear for their safety.'),
 h('When the Bombay High Court has set aside externment orders'),
 p('In '+DCUNHA+' (2 December 2024), the court said: “Mere registration of number of offences by itself does not sustain an externment under Section 56 (1) (b) of the Act.” It also held that “stale cases cannot be taken into aid to pass the externment order”. The man had been removed from several districts for two years. The court found the order excessive and quashed it, with the appeal order.'),
 p('In '+ZALTE+' (31 January 2025), the Aurangabad Bench set aside a two-year order. Two of the cases were land disputes of a civil nature, one case had no chargesheet, the bail orders were not considered, and no reasons were given for the maximum period.'),
 p('From these judgments, the points usually examined are:'),
 ul('Is there a live link between the last offence and the order, or are the cases old?','Did the notice disclose the material that was later relied on?','Are the secret witness statements vague or identical, and did the officer verify them?','Why were several districts covered when the cases are from one area?','Are there reasons for the full two years?','Did the officer consider bail orders, acquittals and closed cases?'),
 p('These are grounds the court has accepted on particular facts. They do not mean every order will be set aside.'),
 h('Externment is not MPDA detention'),
 p('Externment keeps you out of an area. A detention order under the MPDA Act puts you in jail without trial, and has a different procedure. See <a href="/mpda-detention-pune-habeas-corpus/">MPDA detention in Pune</a>.'),
 h('Papers to keep ready'),
 ul('Notice, your reply, and the externment order.','List of all cases with their present stage, and copies of bail and acquittal orders.','Proof of work, business, family and medical needs in the area.','Appeal memo and appeal order, if already decided.'),
 faq(('How long can a person be tadipar?','Up to two years, under Section 58 of the Maharashtra Police Act. The officer should give reasons for the period chosen.'),
  ('Which law is used for tadipar in Maharashtra?','Sections 55, 56, 57 and 57A of the Maharashtra Police Act, 1951.'),
  ('Can I enter the city for a court date?','Do not enter without permission. Section 63 of the Act provides for permission to return temporarily. Apply in advance and carry the permission. Under Section 142, returning without permission can lead to imprisonment of up to two years, and ordinarily not less than six months.'),
  ('Can I go to the High Court without filing the appeal?','The appeal is the remedy given by the Act, so the court will usually ask why it was not used. A direct writ needs strong reasons.'),
  ('Can I be externed if I am on bail in all cases?','An order may still be passed, but the officer should consider the bail orders. In the <em>Zalte</em> case the failure to do so was one of the reasons for setting the order aside.'))])

PAGES['parole-furlough-rejected']=dict(
 title='Difference Between Parole and Furlough, and What to Do if It Is Rejected in Maharashtra',
 seo='Difference Between Parole and Furlough; Remedy if Rejected',
 desc='Parole and furlough meaning, the difference between them, Maharashtra 2024 Rules, and the Bombay High Court remedy if the prison authority rejects your request.',
 kw='difference between parole and furlough, parole and furlough, furlough rejected',
 cta=('Has a parole or furlough application been refused?','Send the rejection order and the reason for leave on WhatsApp. Advocate Akash R. Chikate will tell you if an appeal or a High Court petition is the next step.','Hello Advocate Akash, I read your parole and furlough page. An application has been refused.'),
 parts=[
 p('<strong>In short:</strong> Parole and furlough let a convicted prisoner leave prison for a short time. In Maharashtra they are governed by the Maharashtra Prisons (Bombay Furlough and Parole) Rules, 2024, in force from 2 December 2024. If the prison authority refuses leave without proper reasons, or ignores medical papers, the refusal can be challenged by a criminal writ petition in the Bombay High Court. The leave is not automatic, and some prisoners are not eligible.'),
 h('What is the difference between parole and furlough?'),
 p('<strong>Parole</strong> is given for a specific need, such as serious illness in the family, and needs a reason. <strong>Furlough</strong> is a short break after a certain part of the sentence is served, and needs no special reason. Time spent on furlough is treated as time spent in prison; time on parole is not. The Supreme Court explained this in '+NARAYAN+' (20 October 2021), a case on the earlier Bombay Furlough and Parole Rules.'),
 tbl(['Point','Parole','Furlough'],[
  ['Purpose','To meet a specific need','To break the monotony of prison and keep family ties'],
  ['Reason','Must be shown, with proof','Not needed, but eligibility and conduct are checked'],
  ['Counted as part of the sentence?','No','Yes'],
  ['Is it a right?','No. It depends on sufficient cause.','No. The Supreme Court said the prisoner “does not have an absolute legal right to claim furlough”.'],
  ['Can it be refused?','Yes, if the reason is not sufficient or a rule bars it','Yes, in the public interest or if the prisoner falls in an excluded category']]),
 p('A person who is still facing trial does not apply for parole or furlough. The remedy is <a href="/practice-areas/bail-application/">bail</a>, or <a href="/interim-bail-meaning-pune/">interim bail</a> for a short need.'),
 h('On what grounds is parole given in Maharashtra?'),
 p('Rule 13 of the 2024 Rules, as recorded by the Bombay High Court in '+MANDADE+' (13 October 2026), covers:'),
 ul('serious illness of the spouse or a blood relative;','birth of the prisoner’s child;','marriage of children or siblings;','damage to house and property from floods, fire, earthquake or a similar natural calamity.'),
 p('In that case, a life convict asked for 40 days because his mother needed knee replacement surgery. The prison authority said it was not a serious illness. A Government hospital had certified the need for surgery. The Nagpur Bench held that the medical certificates had not been properly considered, set aside the refusal, and granted parole for 40 days with conditions.'),
 h('Refusal because of a negative police report'),
 p('In '+PAWAR+' (19 August 2025), the Aurangabad Bench dealt with a prisoner refused furlough on the police report and under the new Rules. The court held:'),
 ul('The 2024 Rules apply from 2 December 2024 onwards. They do not apply to applications already pending on that date.','A “negative report without basis and on surmises” ought not to have been considered.','His recent returns on time were relevant.','Keeping a short leave application pending for months defeats its purpose. The new Rules set timelines in Rule 23.'),
 p('The refusal was set aside and the authorities were told to pass a release order, with conditions, within 15 days.'),
 h('Who may not be eligible for furlough'),
 p('Rule 4 of the 2024 Rules has a list of excluded prisoners. The judgments above and the decision they rely on refer to exclusions for certain convictions, including MCOCA and rape or rape with murder, for prisoners sentenced to imprisonment till death, and where a senior police officer reports that release would harm public peace. Check the exact clause used in the rejection order against the Rules.'),
 h('Parole or furlough rejected: what to do'),
 ol('Get a copy of the rejection order and note the rule used.','Check if an appeal is provided to a higher prison authority, and file it in time.','Collect fresh proof, such as a Government hospital certificate for a medical ground.','If the refusal stands, or the need is urgent, consider a criminal writ petition in the High Court.'),
 p('A prisoner who overstays leave risks losing future leave and further action, so return on the date given.'),
 h('Papers to keep ready'),
 ul('Application, rejection order and any appeal order.','Conviction details, sentence served and remission.','Dates of earlier leave and return.','Medical certificates, marriage invitation or other proof of the need.','Name and address proof of the surety.'),
 faq(('What is the meaning of furlough?','Furlough is short leave from prison for a convicted prisoner who has served a set part of the sentence. No special reason is needed, but it can be refused.'),
  ('Can the High Court grant parole directly?','It usually checks whether the refusal was lawful. In the <em>Mandade</em> case it set aside the refusal and itself ordered release for 40 days.'),
  ('Do the 2024 Rules apply to an old application?','According to the 19 August 2025 judgment, applications already pending on 2 December 2024 are to be decided under the earlier rules.'),
  ('Can an undertrial get parole?','These Rules are for convicted prisoners. An undertrial should apply for bail or interim bail.'),
  ('Which court hears petitions from Yerwada Central Prison?','The Bombay High Court at its principal seat in Mumbai.'))])
