import json,re,sys
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/v12-before-bail-cluster'
out={}
# ---- 3085 bail format page
c=json.load(open(B+'/post3085.json'))['content']['raw']
dl='''
<!-- akc-format-downloads -->
<div style="margin:22px 0;padding:16px 18px;border:1px solid #e2ddd6;border-left:4px solid #0E1B2E;border-radius:10px;background:#f6f7fa;color:#1f2533;">
<p style="margin:0 0 8px;font-weight:700;font-size:1.05em;">Download the sample formats (PDF)</p>
<ul style="margin:0 0 8px 1.1rem;">
<li><a href="https://advocateakashchikate.com/wp-content/uploads/2026/11/regular-bail-application-sample-section-483-bnss.pdf" target="_blank" rel="noopener">Regular bail application, Section 483 BNSS (Sessions Court), sample skeleton</a></li>
<li><a href="https://advocateakashchikate.com/wp-content/uploads/2026/11/anticipatory-bail-application-sample-section-482-bnss.pdf" target="_blank" rel="noopener">Anticipatory bail application, Section 482 BNSS, sample skeleton</a></li>
</ul>
<p style="margin:0;font-size:.92em;">These show the structure and what each part must contain. They are not ready-to-file drafts: the grounds have to come from the FIR, remand papers and earlier orders in your case.</p>
</div>
'''
a=c.find('<h2>What changes in an anticipatory bail application</h2>')
assert a>0 and 'akc-format-downloads' not in c
c=c[:a]+dl+c[a:]
old='<p>Formats are easy to find, but a court looks at the facts, sections and grounds of your case. A copied draft often misses these. The office does not provide a fill-in form.</p>'
assert c.count(old)==1
c=c.replace(old,'<p>Yes: the two sample skeletons above (regular bail under Section 483 BNSS and anticipatory bail under Section 482 BNSS) can be downloaded as PDF. Use them to understand the structure. A court decides on the facts, sections and grounds of your case, and a copied draft often misses these, so the final application should be prepared from your case papers.</p>')
rel='<p>Related: <a href="/bail-or-anticipatory-bail-which-to-apply-after-fir/">bail or anticipatory bail: which to apply for after an FIR</a> · <a href="/bailable-non-bailable-offences-bns-list/">bailable and non-bailable offences under BNS</a> · <a href="/bail-bond-surety-documents-pune/">bail bond and surety documents</a> · <a href="/cancellation-of-bail-section-483-bnss/">cancellation of bail</a>.</p>\n'
k=c.find('<p>If you need advice on your situation')
assert k>0
c=c[:k]+rel+c[k:]
out['3085']={'content':c,'meta':{'rank_math_title':'Bail Application Format (PDF): Bail & Anticipatory Bail, Maharashtra','rank_math_description':'Bail application format for Maharashtra with downloadable PDF samples: regular bail under Section 483 BNSS and anticipatory bail under Section 482 BNSS, parts, documents and filing.','rank_math_focus_keyword':'bail application format, bail application pdf, anticipatory bail format'}}
# ---- 3067 section 483 page
c=json.load(open(B+'/post3067.json'))['content']['raw']
rows=[('478','436','Bail in bailable offences (bail as a right)'),('479','436A','Maximum period an undertrial can be detained'),('480','437','Bail in non-bailable offences (Magistrate)'),('481','437A','Bond to appear before the appellate court'),('482','438','Anticipatory bail'),('483','439','Special powers of the High Court and Sessions Court; cancellation in 483(3)'),('484','440','Amount of bond and its reduction'),('485','441','Bond of accused and sureties'),('486','441A','Declaration by sureties'),('487','442','Discharge from custody (release order)'),('488','443','Insufficient sureties'),('489','444','Discharge of sureties'),('490','445','Deposit instead of bond'),('491','446','Forfeiture of bond'),('492','446A','Cancellation of bond and bail bond'),('493','447','Insolvency or death of surety'),('494','448','Bond required from a child'),('495','449','Appeal from orders under Section 491'),('496','450','Levy of amount due on bonds')]
tbl='\n<h2>All bail sections in BNSS at a glance</h2>\n<p>Bail is in Chapter XXXV of the BNSS, Sections 478 to 496. Each replaces a section of the old CrPC:</p>\n<table>\n<tr><th>BNSS section</th><th>Old CrPC</th><th>What it covers</th></tr>\n'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{d}</td></tr>\n' for a,b,d in rows)+'</table>\n<p>Default bail is outside this chapter, in Section 187(3) BNSS (old 167(2) CrPC). Not sure which one applies to you? See <a href="/bail-or-anticipatory-bail-which-to-apply-after-fir/">bail or anticipatory bail after an FIR</a>.</p>\n'
a=c.find('<h2>Section 439 CrPC and Section 483 BNSS: old vs new</h2>')
assert a>0 and 'All bail sections in BNSS at a glance' not in c
c=c[:a]+tbl+c[a:]
old_c='Can bail granted under Section 439 or 483 be cancelled?</h3>'
i=c.find(old_c); j=c.find('</p>',i)
c=c[:j]+' See <a href="/cancellation-of-bail-section-483-bnss/">cancellation of bail under Section 483(3) BNSS</a>.'+c[j:]
out['3067']={'content':c,'meta':{'rank_math_title':'Section 439 CrPC (483 BNSS) and All Bail Sections in BNSS','rank_math_description':'Section 439 CrPC is now Section 483 BNSS. What it allows, which court in Pune, and a table of every bail section in BNSS (478 to 496) with the old CrPC number.'}}
# ---- 2983 mutual divorce
d=json.load(open(B+'/post-mutual.json')); c=d['content']['raw']
old_in='<p><strong>In short:</strong> Mutual consent divorce under Section 13B'
assert c.startswith(old_in)
c=c.replace(old_in,'<p><strong>In short:</strong> The mutual divorce procedure is the same across India: mutual consent divorce under Section 13B',1)
pet='''<h2>What the joint petition contains (13B petition format)</h2><p>The first motion is a joint petition signed by both spouses. A typical petition is laid out like this:</p><table><tr><th>Part</th><th>What it says</th></tr><tr><td>Heading</td><td>In the Family Court at Pune. Petition No. [ ] under Section 13B of the Hindu Marriage Act, 1955 (or Section 28, Special Marriage Act).</td></tr><tr><td>Parties</td><td>Both spouses as joint petitioners, with ages, addresses and occupations.</td></tr><tr><td>Marriage</td><td>Date and place of marriage, the ceremony, and registration details.</td></tr><tr><td>Children</td><td>Names and ages, and who will have custody.</td></tr><tr><td>Separation</td><td>The date from which the spouses have lived separately, at least one year before filing.</td></tr><tr><td>Settlement</td><td>Permanent alimony amount and how it will be paid, return of stridhan, custody and visits, property, and withdrawal of pending cases.</td></tr><tr><td>Declarations</td><td>Consent is free, with no force, fraud or undue influence, and no collusion; no earlier petition between the parties (or its details).</td></tr><tr><td>Jurisdiction</td><td>Why the Pune Family Court has jurisdiction under Section 19.</td></tr><tr><td>Prayer</td><td>A decree of divorce by mutual consent; and, if sought, waiver of the six-month period by a separate application.</td></tr></table><p>The consent terms are usually signed separately and annexed, with affidavits of both spouses.</p>'''
a=c.find('<h2>Can the six-month waiting period be waived?</h2>')
assert a>0
c=c[:a]+pet+c[a:]
faq_add='''<h3>Can mutual divorce be done in 15 days?</h3><p>Not ordinarily. Even with a waiver of the six-month period, the court has to record both statements and be satisfied about the settlement, which takes more than one hearing. A few weeks to two months is the realistic best case when everything is agreed and the waiver is allowed.</p><h3>Can mutual divorce be done without going to court, or online?</h3><p>No. A divorce needs a decree from the Family Court. A spouse living abroad may be permitted to appear by video conference, at the court's discretion, but the case is still filed and decided in court.</p><h3>Can we file for mutual divorce within one year of marriage?</h3><p>Not ordinarily. Section 13B requires one year of living separately, and Section 14 of the Act bars a divorce petition within one year of the marriage unless the court allows it in a case of exceptional hardship.</p><h3>What is the section for mutual divorce?</h3><p>Section 13B of the Hindu Marriage Act, 1955 for Hindus, Buddhists, Jains and Sikhs; Section 28 of the Special Marriage Act, 1954 for registered and inter-faith marriages; and Section 10A of the Divorce Act, 1869 for Christian couples.</p>'''
k=c.find('<h3>What does mutual consent divorce cost?</h3>')
assert k>0
c=c[:k]+faq_add+c[k:]
out['2983']={'content':c,'title':'Mutual Divorce Procedure in Pune (Section 13B): Steps, Petition, Time and 6-Month Waiver','meta':{'rank_math_title':'Mutual Divorce Procedure in Pune: Section 13B Steps & Time','rank_math_description':'Mutual divorce procedure under Section 13B: conditions, joint petition format, consent terms, steps at the Pune Family Court, 6-month waiver, documents and realistic time.','rank_math_focus_keyword':'mutual divorce procedure, mutual consent divorce pune, mutual divorce process in india'}}
json.dump(out,open('upg.json','w'),ensure_ascii=False)
print({k:len(v['content']) for k,v in out.items()})
