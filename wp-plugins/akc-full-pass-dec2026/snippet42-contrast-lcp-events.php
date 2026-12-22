/**
 * AKC full pass (Dec 2026): contrast, duplicate WhatsApp button, LCP image priority,
 * and three extra click events (email_click, directions_click, form_start).
 * Events carry only page path and link location. No form values are ever sent.
 */
add_filter( 'post_thumbnail_html', function ( $html ) {
	static $done = false;
	if ( $done || is_admin() || ! is_singular() || ! in_the_loop() && ! did_action( 'wp_body_open' ) ) {
		return $html;
	}
	$done = true;
	$html = str_replace( 'loading="lazy"', 'loading="eager"', $html );
	if ( false === strpos( $html, 'fetchpriority=' ) ) {
		$html = preg_replace( '/<img /', '<img fetchpriority="high" ', $html, 1 );
	}
	return $html;
}, 20 );

add_action( 'wp_head', function () {
	if ( is_admin() ) { return; }
	echo "<link rel=\"preconnect\" href=\"https://i0.wp.com\" crossorigin>\n";
	echo '<style id="akc-fullpass-css">'
		. '.akc-sticky-bar a.akc-bar-wa,.akc-sticky-bar a.akc-bar-wa span,a.akc-wa-float,a.akc-wa-float span{color:#0E1B2E!important}'
		. '.akc-cta a.akc-autolink,.akc-cta .article-body a{color:#E3C565!important}'
		. 'aside div>h5{color:#7A5A10!important}'
		. '@media (min-width:769px){body:has(.akc-wa-float) .float-btns .float-whatsapp{display:none!important}body:has(.akc-wa-float) .float-btns{bottom:96px!important}}'
		. '</style>' . "\n";
}, 99 );

add_action( 'wp_footer', function () {
	if ( is_admin() ) { return; }
	?>
<script id="akc-fullpass-events">
(function(){
  function send(name,p){p=p||{};p.page_path=location.pathname;if(typeof window.gtag==='function'){window.gtag('event',name,p);}else{(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:name},p));}}
  function loc(a){if(a.closest('header,nav'))return 'header';if(a.closest('footer'))return 'footer';if(a.closest('[class*="sticky"],.float-btns'))return 'sticky';return 'content';}
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(/^mailto:/i.test(h)){send('email_click',{cta_location:loc(a)});}
    else if(/google\.[a-z.]+\/maps|maps\.google\.|maps\.app\.goo\.gl|goo\.gl\/maps/i.test(h)&&!/\/embed/i.test(h)){send('directions_click',{cta_location:loc(a)});}
  },true);
  var started=false;
  document.addEventListener('focusin',function(e){
    if(started)return;var f=e.target.closest&&e.target.closest('form.wpcf7-form,.akc-lm-form');if(!f)return;
    started=true;send('form_start',{form_type:f.classList.contains('wpcf7-form')?'contact':'lead_magnet'});
  },true);
})();
</script>
	<?php
}, 99 );
