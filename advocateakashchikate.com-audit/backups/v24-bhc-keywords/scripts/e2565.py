import sys; sys.path.insert(0,'../p18')
from fx import api, rep
r=open('pa2565.raw.html').read()
A='''<h2>When anticipatory bail is not available</h2>
<p>Section 482 BNSS is the general rule, but some laws switch it off. In these cases a court cannot grant anticipatory bail, and the person must seek regular bail after arrest:</p>
<ul>
<li><strong>Certain sexual offences against girls:</strong> Section 482(4) BNSS says the section does not apply to an accusation under Section 65 BNS (rape of a woman under 16 or under 12) or Section 70(2) BNS (gang rape of a woman under 18).</li>
<li><strong>MCOCA:</strong> Section 21(3) of the Maharashtra Control of Organised Crime Act, 1999 excludes anticipatory bail. See <a href="/mcoca-charges-bail-defence-maharashtra/">MCOCA bail and defence</a>.</li>
<li><strong>SC/ST Atrocities Act:</strong> Section 18 bars it. The Supreme Court has said the bar does not apply where the complaint does not make out a prima facie case under the Act. See <a href="/practice-areas/sc-st-atrocities-act-defence/">SC/ST Atrocities Act defence</a>.</li>
<li><strong>UAPA:</strong> Section 43D(4) of the Unlawful Activities (Prevention) Act, 1967 excludes it.</li>
</ul>
<p>Anticipatory bail is also not needed for a bailable offence, where bail is a right at the police station.</p>

<h2>Anticipatory bail, regular bail and interim bail compared</h2>
<table>
<thead><tr><th></th><th>Anticipatory bail</th><th>Regular bail</th><th>Interim bail</th></tr></thead>
<tbody>
<tr><td>When</td><td>Before arrest</td><td>After arrest, while in custody</td><td>Short-term, while a bail or anticipatory bail application is pending</td></tr>
<tr><td>Section</td><td>482 BNSS (old 438 CrPC)</td><td>480 and 483 BNSS (old 437 and 439 CrPC)</td><td>Court's power in a pending application</td></tr>
<tr><td>Which court</td><td>Sessions Court or High Court</td><td>Magistrate, Sessions Court or High Court</td><td>The court hearing the main application</td></tr>
<tr><td>Effect</td><td>If arrested, you must be released on the court's terms</td><td>Release from custody on bond</td><td>Protection or release until the next date or the final order</td></tr>
</tbody>
</table>
<p>More on the other two: <a href="/practice-areas/bail-application/">regular bail in Pune</a> and <a href="/interim-bail-meaning-pune/">interim bail meaning</a>.</p>

<h2>Documents to collect</h2>'''
r=rep(r,'<h2>Documents to collect</h2>',A)
B='''<h2>Anticipatory bail in Hindi and Marathi</h2>
<div lang="hi"><p><strong>हिंदी में:</strong> अग्रिम जमानत (anticipatory bail) गिरफ्तारी से पहले मिलने वाली जमानत है, धारा 482 BNSS (पुरानी धारा 438 CrPC) के तहत। गैर-जमानती अपराध में गिरफ्तारी का डर हो, तो सेशन्स कोर्ट या हाई कोर्ट में अर्जी दी जा सकती है। अगर कोर्ट जमानत दे, तो गिरफ्तारी होने पर पुलिस को कोर्ट की शर्तों पर छोड़ना होता है। विस्तार से: <a href="/agrim-jamanat-anticipatory-bail-hindi-pune/">अग्रिम जमानत (हिंदी)</a>।</p></div>
<div lang="mr"><p><strong>मराठीत:</strong> अटकपूर्व जामीन म्हणजे अटक होण्यापूर्वी मिळणारा जामीन, कलम 482 BNSS (जुने कलम 438 CrPC) अंतर्गत. अजामीनपात्र गुन्ह्यात अटकेची भीती असेल तर सत्र न्यायालय किंवा उच्च न्यायालयात अर्ज करता येतो. न्यायालयाने जामीन दिल्यास, अटक झाली तरी पोलिसांना न्यायालयाच्या अटींवर सोडावे लागते.</p></div>
<p><em>Plain-language summaries, not official translations.</em></p>

<h2>Frequently asked questions</h2>'''
r=rep(r,'<h2>Frequently asked questions</h2>',B)
api('/wp-json/wp/v2/practice_area/2565',dict(content=r))
assert api('/wp-json/wp/v2/practice_area/2565?context=edit')['content']['raw']==r
open('pa2565.new.html','w').write(r); print('2565 ok',len(r.split()))
