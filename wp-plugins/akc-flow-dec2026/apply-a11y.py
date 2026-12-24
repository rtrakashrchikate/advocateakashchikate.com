import sys,json,os; sys.path[:0]=['../p39','../p18']
from slot import run
P='/home/user/advocateakashchikate.com/'; B=P+'advocateakashchikate.com-audit/backups/a11y-24dec/'; os.makedirs(B,exist_ok=True)
E=[['T','header.php','@END','\n<main id="main-content">\n'],
['T','footer.php','<!-- ══ FOOTER ══ -->','</main>\n<!-- ══ FOOTER ══ -->'],
['T','footer.php','<h5>','<h5 role="heading" aria-level="2">'],
['T','single.php','<h4 style="color:var(--white)','<h4 role="heading" aria-level="2" style="color:var(--white)'],
['T','single-practice_area.php','<h4 style="color:var(--white)','<h4 role="heading" aria-level="2" style="color:var(--white)'],
['T','single-case_result.php','<h4 style="color:var(--white)','<h4 role="heading" aria-level="2" style="color:var(--white)'],
['P','akc-content/quick-answers.php',".akc-qa p{margin:0}",".akc-qa p{margin:0}.article-body .akc-cta-note p,.article-body .akc-cta-note strong{color:#fff}article>div>p[style*='--gray-400'],article>div>p[style*='--gray-400'] strong{color:#4b5563!important}aside a[style*='/contact/'],aside>div>a[style*='text-align: center'],aside>div>a[style*='text-align:center']{color:#d5dae6}"]]
r=run(r"""$n=array();$old=array();foreach($q['e'] as $e){$f=($e[0]=='T'?get_template_directory():WP_PLUGIN_DIR).'/'.$e[1];if(!isset($n[$f])){$n[$f]=$old[$f]=file_get_contents($f);}if($e[2]==='@END'){if(strpos($n[$f],'<main')!==false)return array('err'=>$f);$n[$f]=rtrim($n[$f]).$e[3];}else{if(strpos($n[$f],$e[2])===false)return array('err'=>array($e,$f));$n[$f]=str_replace($e[2],$e[3],$n[$f]);}}
foreach($n as $f=>$c)token_get_all($c,TOKEN_PARSE);if(!$q['go'])return array('ok'=>array_map('strlen',$n),'tail'=>substr($old[get_template_directory().'/header.php'],-160));foreach($n as $f=>$c)file_put_contents($f,$c);if(function_exists('opcache_reset'))opcache_reset();return array('old'=>$old,'new'=>$n);""",{'e':E,'go':'go' in sys.argv})
if 'old' in r:
    json.dump(r['old'],open(B+'files.json','w'),ensure_ascii=False,indent=1); json.dump(r['new'],open('../lh/new.json','w')); print('saved',len(r['old']))
else: print(r)
