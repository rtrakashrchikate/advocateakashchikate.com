import sys; sys.path.insert(0,'../p18'); sys.path.insert(0,'.')
from fx import rep
from cta import CTA
r=open('3069.raw.html').read()
r=rep(r,'<p><strong>In short:</strong> Section 482 CrPC saved the inherent powers of the High Court. Since 1 July 2024 the same power sits in <strong>Section 528 BNSS</strong>, with the same wording.',
 '<p><strong>In short:</strong> <strong>Section 528 BNSS</strong> saves the inherent powers of the High Court. It replaced Section 482 CrPC on 1 July 2024, with the same wording.')
# application section, before Maharashtra section
APP='''<h2>Application under Section 528 BNSS: what it contains</h2>
<p>An application under Section 528 BNSS is filed only in the High Court. In the Bombay High Court, a petition that relies on Section 528 alone is usually filed as a Criminal Application. One that also invokes Article 226 of the Constitution is filed as a Criminal Writ Petition. The registry's current practice decides the exact form.</p>
<p>The application is drafted on the facts of each case, so there is no standard format to copy. It usually contains:</p>
<ul>
<li><strong>Parties:</strong> the accused as applicant, and the State of Maharashtra and the complainant as respondents.</li>
<li><strong>FIR details:</strong> the police station, crime number, date and the sections applied.</li>
<li><strong>Facts and chronology:</strong> a short, dated account of what happened, and the present stage of the case.</li>
<li><strong>Grounds:</strong> why the case falls within the recognised categories, such as no offence being disclosed even if the allegations are taken as true, a civil dispute given a criminal colour, or a genuine settlement.</li>
<li><strong>Disclosure:</strong> whether any other petition on the same cause has been filed before.</li>
<li><strong>Prayer:</strong> to quash the FIR and all proceedings arising from it. After a chargesheet, the prayer should also cover the chargesheet and the Magistrate's order taking cognisance.</li>
<li><strong>Interim relief, if needed:</strong> for example, a stay of the trial. This is discretionary and not granted as a matter of course.</li>
<li><strong>Affidavit, vakalatnama and annexures:</strong> the FIR, the chargesheet if filed, court orders and the documents relied on.</li>
</ul>
<p>The BNSS does not prescribe a time limit for this application. Even so, unexplained delay can count against the applicant, so it should be filed once the grounds are clear. The documents to collect are listed in the <a href="/quash-fir-india/">quashing petition guide</a>.</p>

<h2>Maharashtra and Bombay High Court</h2>'''
r=rep(r,'<h2>Maharashtra and Bombay High Court</h2>',APP)
LANG='''<h2>Section 528 BNSS in Hindi and Marathi</h2>
<div lang="hi">
<p><strong>हिंदी में सारांश:</strong> धारा 528 BNSS (पुरानी धारा 482 CrPC) उच्च न्यायालय की अंतर्निहित शक्तियों को बचाती है। इसके तहत हाईकोर्ट FIR या आपराधिक मामला रद्द (quash) कर सकता है, ताकि अदालत की प्रक्रिया का दुरुपयोग रोका जा सके या न्याय सुनिश्चित हो सके। यह शक्ति केवल हाईकोर्ट के पास है, मजिस्ट्रेट या सेशंस कोर्ट के पास नहीं। हाईकोर्ट इसका इस्तेमाल सावधानी से करता है और सबूतों को परखने के लिए मिनी-ट्रायल नहीं करता।</p>
</div>
<div lang="mr">
<p><strong>मराठीत सारांश:</strong> कलम 528 BNSS (जुने कलम 482 CrPC) उच्च न्यायालयाचे अंतर्निहित अधिकार जपते. याअंतर्गत उच्च न्यायालय FIR किंवा फौजदारी खटला रद्द करू शकते. सविस्तर माहिती: <a href="/mr-fir-quashing-bombay-high-court-pune/">FIR रद्द करणे – मुंबई उच्च न्यायालय</a>.</p>
</div>
<p><em>These summaries are plain-language explanations, not official translations of the Act.</em></p>

<h2>Frequently asked questions</h2>'''
r=rep(r,'<h2>Frequently asked questions</h2>',LANG)
FAQ_ADD='''<h3>What is an application under Section 528 BNSS?</h3>
<p>It is an application to the High Court asking it to use its inherent powers, most often to quash an FIR, a chargesheet or a criminal case. In the Bombay High Court it is usually filed as a Criminal Application. See the section above on what it contains.</p>

<h3>Is there a time limit for filing under Section 528 BNSS?</h3>
<p>No time limit is prescribed. But the High Court can take unexplained delay into account, and the stage of the case affects what can be challenged, so it is better not to wait.</p>

<h3>Can a Magistrate or Sessions Court use inherent powers to quash an FIR?</h3>'''
r=rep(r,'<h3>Can a Magistrate or Sessions Court use inherent powers to quash an FIR?</h3>',FAQ_ADD)
cta=CTA('Thinking of a Section 528 application?',
 'Send the FIR copy, or the FIR number and police station, on WhatsApp. Advocate Akash R. Chikate, Shivajinagar, Pune, will read it and tell you whether a quashing application in the Bombay High Court is the right route.',
 'Hello Advocate Akash, I read your Section 528 BNSS page. I want to know if my FIR can be quashed.',
 '<a href="/practice-areas/fir-quashing/" style="color:#C9A227;">FIR quashing at the Bombay High Court</a> · <a href="/bombay-high-court-lawyer-pune/" style="color:#C9A227;">Bombay High Court matters</a>')
r=rep(r,'<p>If you need advice on your situation, you can contact the office.</p>', cta)
open('3069.new.html','w').write(r)
print(len(r))
