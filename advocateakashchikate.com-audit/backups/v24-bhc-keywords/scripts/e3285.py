import sys,re; sys.path.insert(0,'../p18')
from fx import rep
r=open('3285.raw.html').read()
r=rep(r,'<p>You will also see it called a "quash petition", "quashing petition",',
 '<p><strong>What is a quashing petition in the High Court?</strong> It is a petition asking the High Court to quash, that is cancel, an FIR or a criminal case. You will also see it called a "quash petition", "quashing petition",')
old_para='<p>Substantially, yes. If you are holding an older article or judgment that cites Section 482, the power it describes now sits in Section 528 BNSS. Both preserve the High Court\'s inherent power to give effect to orders, prevent abuse of the process of any court and secure the ends of justice.</p>'
new_para='<p>Substantially, yes. If you are holding an older article or judgment that cites Section 482, the power it describes now sits in Section 528 BNSS. Both preserve the High Court\'s inherent power to give effect to orders, prevent abuse of the process of any court and secure the ends of justice. The wording is the same, except that "Code" became "Sanhita". For the full text, its scope and what an application contains, see <a href="/section-482-crpc-section-528-bnss-quashing-fir-bombay-high-court/">Section 528 BNSS (old Section 482 CrPC) explained</a>.</p>'
r=rep(r,old_para,new_para)
m=re.findall(r'<!-- wp:table -->\n<figure class="wp-block-table"><table>\n<thead>\n<tr><th>Criterion</th><th>Section 482 CrPC</th>.*?<!-- /wp:table -->\n\n',r,flags=re.S)
assert len(m)==1; r=r.replace(m[0],'')
r=rep(r,'<p>It means a petition asking the High Court to cancel an FIR or a criminal case. "Quash" means to set aside. It is filed under Section 528 BNSS, which was Section 482 CrPC before 1 July 2024.</p>',
 '<p>It means a petition asking the High Court to cancel an FIR or a criminal case. "Quash" means to set aside. It is filed under Section 528 BNSS, which was Section 482 CrPC before 1 July 2024. In Hindi it is often called <span lang="hi">FIR रद्द करने की याचिका</span>, and in Marathi <span lang="mr">FIR रद्द करण्याची याचिका</span>. See the <a href="/mr-fir-quashing-bombay-high-court-pune/">Marathi guide</a>.</p>')
r=rep(r,'<li><a href="/section-482-crpc-section-528-bnss-quashing-fir-bombay-high-court/">Section 482 CrPC / Section 528 BNSS: quashing an FIR</a></li>',
 '<li><a href="/section-482-crpc-section-528-bnss-quashing-fir-bombay-high-court/">Section 528 BNSS (old 482 CrPC): meaning and application</a></li>')
open('3285.new.html','w').write(r); print(len(r))
