/**
 * AKC week 2 fixes (Dec 2026), owner approved 3 Dec ("Q1–Q8 yes").
 * Q3: wp-i18n inline "after" script waits for DOMContentLoaded (W3TC defers wp-i18n, which caused "wp is not defined").
 * Q4: WCAG AA contrast for gold text on light backgrounds and faint footer text. Gold on navy is unchanged.
 * Q6: real meta description for the /practice-areas/ archive.
 * Deactivate to undo all three.
 */
add_action( 'wp_enqueue_scripts', function () {
	$ws = wp_scripts();
	$after = $ws->get_data( 'wp-i18n', 'after' );
	if ( ! $after ) {
		return;
	}
	$wrapped = array();
	foreach ( (array) $after as $js ) {
		if ( is_string( $js ) && '' !== trim( $js ) ) {
			$wrapped[] = "document.addEventListener('DOMContentLoaded',function(){if(window.wp&&wp.i18n){" . $js . '}});';
		}
	}
	$ws->add_data( 'wp-i18n', 'after', $wrapped );
}, 999 );

add_action( 'wp_head', function () {
	$light = 'section:not(.section-dark):not([style*="navy"]):not([class*="hero"])';
	echo '<style id="akc-contrast-css">'
		. '.article-body a{color:#8a6516}'
		. $light . ' .section-label,' . $light . ' .section-title span{color:#8a6516}'
		. 'footer .footer-brand p{color:rgba(255,255,255,.62)}'
		. 'footer .footer-contact-item span[style*="0.25"]{color:rgba(255,255,255,.62)!important}'
		. 'footer .footer-bottom p,footer .footer-bottom-links a{color:rgba(255,255,255,.62)}'
		. '.blog-article p[style*="--gray-400"]{color:#5f6672!important}'
		. '.content-sidebar-grid aside div:not([style*="navy"])>h5{color:#8a6516}'
		. '</style>';
}, 40 );

if ( ! function_exists( 'akc_pa_archive_desc' ) ) {
	function akc_pa_archive_desc( $d ) {
		return is_post_type_archive( 'practice_area' )
			? 'Criminal law practice areas at the Shivajinagar, Pune office: regular and anticipatory bail, FIR quashing, trials, appeals, cyber crime, NDPS and POCSO.'
			: $d;
	}
}
add_filter( 'rank_math/frontend/description', 'akc_pa_archive_desc', 20 );
add_filter( 'rank_math/opengraph/facebook/og_description', 'akc_pa_archive_desc', 20 );
add_filter( 'rank_math/opengraph/twitter/twitter_description', 'akc_pa_archive_desc', 20 );
