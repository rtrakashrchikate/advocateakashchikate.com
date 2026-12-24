/**
 * AKC menu index (23 Dec 2026). Replaces the theme's mobile menu with a grouped, scrollable index
 * and adds "High Court" to the desktop bar. Undo: deactivate this snippet and clear the caches.
 * Keeps the theme's .mobile-nav / .mobile-nav-close / .open hooks, so the theme script still works.
 */
if ( ! function_exists( 'akc_menu_index_html' ) ) {
	function akc_menu_index_html() {
		$groups = array(
			'Bail' => array(
				'/practice-areas/bail-application/'             => 'Regular bail after arrest',
				'/practice-areas/anticipatory-bail/'            => 'Anticipatory bail',
				'/practice-areas/default-bail-undertrial-release/' => 'Default bail',
				'/bail-rejected-sessions-court-pune-what-next/' => 'Bail refused: what next',
				'/economic-offences-bail-bombay-high-court/'    => 'Bail in economic offences',
			),
			'Bombay High Court' => array(
				'/bombay-high-court-lawyer-pune/' => 'All High Court matters',
				'h:1' => 'Bail',
				'/practice-areas/anticipatory-bail/#high-court' => 'Anticipatory bail (ABA)',
				'/practice-areas/sc-st-atrocities-act-defence/#high-court-appeal' => 'SC/ST Act: appeal for ABA',
				'/ndps-act-bail-pune/#high-court' => 'NDPS bail',
				'/mcoca-charges-bail-defence-maharashtra/#high-court' => 'MCOCA bail',
				'/pocso-act-cases-pune-accused-families/#high-court' => 'POCSO bail',
				'/bail-rejected-sessions-court-pune-what-next/' => 'Bail refused by Sessions Court',
				'/cancellation-of-bail-section-483-bnss/' => 'Cancellation of bail',
				'h:2' => 'Quashing and revision',
				'/practice-areas/fir-quashing/' => 'FIR quashing',
				'/bombay-high-court-lawyer-pune/criminal-revision/' => 'Criminal revision',
				'/practice-areas/discharge-application/#high-court' => 'Discharge refused',
				'h:3' => 'After conviction',
				'/practice-areas/criminal-appeals-suspension-of-sentence/' => 'Appeal and suspension of sentence',
				'/bombay-high-court-lawyer-pune/parole-furlough-rejected/' => 'Parole and furlough',
				'h:4' => 'Writ petitions',
				'/bombay-high-court-lawyer-pune/criminal-writ-petition/' => 'Criminal writ: the five writs',
				'/bombay-high-court-lawyer-pune/habeas-corpus-petition/' => 'Habeas corpus',
				'/bombay-high-court-lawyer-pune/writ-of-mandamus-police-directions/' => 'Mandamus: directions to police',
				'/mpda-detention-pune-habeas-corpus/' => 'MPDA detention',
				'/bombay-high-court-lawyer-pune/externment-tadipar-order-challenge/' => 'Externment (tadipar)',
			),
			'Criminal cases' => array(
				'/practice-areas/criminal-defence/'                => 'Criminal defence: overview',
				'/practice-areas/police-notice-section-35-bnss/'   => 'Police notice (Section 35 BNSS)',
				'/practice-areas/sessions-trial-defence/'          => 'Sessions trial',
				'/practice-areas/498a-domestic-violence-defence/'  => '498A and domestic violence',
				'/practice-areas/ndps-drug-offence-defence/'       => 'NDPS',
				'/practice-areas/pocso-defence/'                   => 'POCSO',
				'/practice-areas/mcoca-defence/'                   => 'MCOCA',
				'/practice-areas/cyber-it-law/'                    => 'Cyber crime and frozen accounts',
				'/practice-areas/eow-financial-crimes-defence/'    => 'EOW and MPID',
				'/practice-areas/anti-corruption-acb-defence/'     => 'Anti-corruption (ACB)',
			),
		);
		$links = array(
			'/practice-areas/family-law-divorce/' => 'Divorce and family',
			'/practice-areas/'                    => 'All practice areas',
			'/blog/'                              => 'Legal guides',
			'/about/'                             => 'About',
			'/contact/'                           => 'Contact',
		);
		$path = trailingslashit( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH ) );
		$a = function ( $u, $t, $c = '' ) use ( $path ) {
			$cur = $u === $path ? ' aria-current="page"' : '';
			return '<a href="' . esc_url( home_url( $u ) ) . '"' . ( $c ? ' class="' . $c . '"' : '' ) . $cur . '>' . esc_html( $t ) . '</a>';
		};
		$h  = '<div class="mobile-nav akc-mx" id="akc-mx" role="dialog" aria-modal="true" aria-label="Menu">';
		$h .= '<div class="akc-mx-top"><span class="akc-mx-name">Adv. Akash R. Chikate</span>';
		$h .= '<button type="button" class="mobile-nav-close" aria-label="Close menu"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path d="M5 5l14 14M19 5L5 19" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button></div>';
		$h .= '<nav class="akc-mx-body" aria-label="Site index">';
		$h .= $a( '/practice-areas/police-custody-remand/', 'Someone arrested? Start here', 'akc-mx-urgent' );
		foreach ( $groups as $name => $items ) {
			$h .= '<details' . ( isset( $items[ $path ] ) ? ' open' : '' ) . '><summary>' . esc_html( $name ) . '</summary><div class="akc-mx-sub">';
			foreach ( $items as $u => $t ) { $h .= 0 === strpos( $u, 'h:' ) ? '<p class="akc-mx-h">' . esc_html( $t ) . '</p>' : $a( $u, $t ); }
			$h .= '</div></details>';
		}
		foreach ( $links as $u => $t ) { $h .= $a( $u, $t, 'akc-mx-row' ); }
		$h .= '<p class="akc-mx-foot">Shivajinagar, Pune<br>Mon–Sat, 10 AM – 7 PM</p></nav></div>';
		return $h;
	}
	function akc_menu_index_filter( $html ) {
		if ( ! is_string( $html ) || false === strpos( $html, '<div class="mobile-nav">' ) ) { return $html; }
		$new = akc_menu_index_html();
		$out = preg_replace_callback( '~<div class="mobile-nav">.*?</div>~s', function () use ( $new ) { return $new; }, $html, 1 );
		if ( null === $out ) { return $html; }
		return $out;
	}
}
add_action( 'template_redirect', function () {
	if ( is_admin() || is_feed() || is_robots() ) { return; }
	ob_start( 'akc_menu_index_filter' );
}, 1 );

// Runs on the final HTML, because the Bail links are added to this bar by another snippet.
add_filter( 'w3tc_process_content', function ( $html ) {
	if ( is_admin() || is_feed() || ! is_string( $html ) || false !== strpos( $html, 'akc-nav-hc' ) ) { return $html; }
	return preg_replace( '~(<ul class="nav-links">.*?)(<li[^>]*>\s*<a [^>]*href="[^"]*/about/"[^>]*>\s*About\s*</a>\s*</li>)~s',
		'$1<li class="akc-nav-hc"><a href="' . esc_url( home_url( '/bombay-high-court-lawyer-pune/' ) ) . '">High Court</a></li>$2', $html, 1 ) ?? $html;
}, 1000 );

add_action( 'wp_head', function () { ?>
<style id="akc-mx-css">
.mobile-nav.akc-mx{z-index:10000;background:#0A1628;align-items:stretch;justify-content:flex-start;gap:0;text-align:left}
.akc-mx-top{flex:none;display:flex;align-items:center;justify-content:space-between;padding:14px 12px 14px 24px;border-bottom:1px solid rgba(201,160,48,.45)}
.akc-mx-name{font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:1.15rem;color:#fff}
.akc-mx .mobile-nav-close{position:static;width:48px;height:48px;display:grid;place-items:center;color:#fff}
.akc-mx-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:18px 24px calc(28px + env(safe-area-inset-bottom))}
.mobile-nav.akc-mx a,.akc-mx summary{display:flex;align-items:center;justify-content:space-between;min-height:56px;margin:0;font-family:'Playfair Display',Georgia,serif;font-size:1.35rem;font-weight:500;line-height:1.25;color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.12)}
.akc-mx summary{cursor:pointer;list-style:none}
.akc-mx summary::-webkit-details-marker{display:none}
.akc-mx summary::after{content:"";flex:none;width:9px;height:9px;margin:-5px 6px 0 14px;border:solid #C9A030;border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .2s}
.akc-mx details[open]>summary{color:#E3C565;border-bottom-color:transparent}
.akc-mx details[open]>summary::after{transform:rotate(-135deg);margin-top:5px}
.akc-mx details[open]{border-bottom:1px solid rgba(255,255,255,.12)}
.akc-mx-sub{padding:0 0 14px 14px;margin-left:2px;border-left:2px solid #C9A030}
.mobile-nav.akc-mx .akc-mx-sub a{min-height:46px;font-family:'Inter',system-ui,sans-serif;font-size:1rem;font-weight:400;color:#DDE3EE;border:0}
.mobile-nav.akc-mx a.akc-mx-urgent{min-height:54px;margin-bottom:8px;padding:0 16px;font-family:'Inter',system-ui,sans-serif;font-size:1rem;font-weight:600;background:#C9A030;color:#0A1628;border:0;border-radius:4px}
.mobile-nav.akc-mx a[aria-current]{color:#E3C565}
.mobile-nav.akc-mx a.akc-mx-urgent[aria-current]{color:#0A1628}
.akc-mx-foot{margin:22px 0 0;font-size:.9rem;line-height:1.6;color:#AEB9CC}
.akc-mx a:focus-visible,.akc-mx summary:focus-visible,.akc-mx button:focus-visible{outline:2px solid #E3C565;outline-offset:3px}
.akc-mx-h{margin:16px 0 2px;font-family:'Inter',system-ui,sans-serif;font-size:.8rem;font-weight:600;letter-spacing:.04em;color:#E3C565}
[id^="high-court"]{scroll-margin-top:104px}
/* Two-column tables fit a phone without sideways scrolling. */
@media(max-width:640px){table:not(:has(tr>:nth-child(3))){min-width:0!important;width:100%!important;table-layout:auto}table:not(:has(tr>:nth-child(3))) :is(td,th){white-space:normal!important;overflow-wrap:break-word;padding-left:10px;padding-right:10px}}
/* The logo already links home; this makes room for High Court. */
.nav-links>li:first-child{display:none}
html.akc-mx-lock,html.akc-mx-lock body{overflow:hidden}
@media(max-width:768px){.mobile-nav.akc-mx{bottom:calc(65px + env(safe-area-inset-bottom))}.akc-mx-body{padding-bottom:28px}}
@media(prefers-reduced-motion:no-preference){.mobile-nav.akc-mx.open{animation:akcmx .22s ease-out}@keyframes akcmx{from{opacity:0;transform:translateY(-10px)}}}
@media(prefers-reduced-motion:reduce){.akc-mx summary::after{transition:none}}
</style>
<?php }, 100 );

add_action( 'wp_footer', function () { ?>
<script id="akc-mx-js">
(function(){
  var m=document.getElementById('akc-mx'),b=document.querySelector('.hamburger');if(!m||!b)return;
  var x=m.querySelector('.mobile-nav-close'),was=false;
  m.addEventListener('click',function(e){var a=e.target.closest('a[href*="#"]');if(a&&a.pathname===location.pathname){x.click();setTimeout(function(){var t=document.getElementById(a.hash.slice(1));if(t)t.scrollIntoView();},60);}});
  b.setAttribute('aria-controls','akc-mx');b.setAttribute('aria-expanded','false');
  new MutationObserver(function(){
    var o=m.classList.contains('open');if(o===was)return;was=o;
    b.setAttribute('aria-expanded',String(o));document.documentElement.classList.toggle('akc-mx-lock',o);
    (o?x:b).focus({preventScroll:true});
  }).observe(m,{attributes:true,attributeFilter:['class']});
  document.addEventListener('keydown',function(e){
    if(!was)return;
    if(e.key==='Escape'){m.classList.remove('open');return;}
    if(e.key!=='Tab')return;
    var f=[].filter.call(m.querySelectorAll('a,summary,button'),function(n){return n.offsetParent!==null||n.getClientRects().length;});
    var a=f[0],z=f[f.length-1];
    if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus();}
    else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}
  });
  addEventListener('resize',function(){if(was&&getComputedStyle(b).display==='none')m.classList.remove('open');});
})();
</script>
<?php }, 100 );
