/**
 * AKC guide pages (22 Dec 2026, owner instruction "minimise personal data, make downloads optional, ensure downloads work").
 * The 10 /free-...-guide/ pages stay noindex (thin, and they duplicate full articles).
 * Guides 1–8: a direct PDF download link is added above the form, so the form becomes optional.
 * Guides 9–10 have no PDF configured, so the form (which delivered nothing) is hidden and readers are sent to the full article.
 * The privacy line no longer mentions "legal updates". A guide_download GA4 event fires on direct download (no personal data).
 * Front end only; rewrites the final HTML of those 10 pages. Deactivate to undo.
 */
if ( ! function_exists( 'akc_guides_min_filter' ) ) {
	function akc_guides_min_filter( $html ) {
		if ( ! is_string( $html ) || false === strpos( $html, 'akc-lm-form' ) ) {
			return $html;
		}
		$pdfs = get_option( 'akc_lm_pdf_urls', array() );
		$fallback = array(
			9  => array( '/consumer-court-pune-how-to-file-complaint/', 'How to file a consumer complaint in Pune' ),
			10 => array( '/mutual-consent-divorce-pune/', 'Mutual consent divorce in Pune' ),
		);
		for ( $id = 1; $id <= 10; $id++ ) {
			$box = '<div class="akc-lm-form-box" id="akc-lm-form-box-' . $id . '">';
			if ( false === strpos( $html, $box ) ) {
				continue;
			}
			if ( ! empty( $pdfs[ $id ] ) ) {
				$direct = '<p class="akc-lm-direct" style="margin:0 0 12px;text-align:center;"><a class="akc-lm-direct-link" data-guide="' . $id . '" href="' . esc_url( $pdfs[ $id ] ) . '" download style="display:inline-block;font-weight:700;padding:10px 16px;border-radius:6px;background:#C9A227;color:#0E1B2E;text-decoration:none;">Download the PDF</a><br><small>No details needed.</small></p>'
					. '<p class="akc-lm-or" style="margin:0 0 8px;font-size:13px;text-align:center;">Or, if you prefer, have it sent to your email:</p>';
				$html = str_replace( $box, $box . $direct, $html );
			} elseif ( isset( $fallback[ $id ] ) ) {
				$note = '<p class="akc-lm-direct" style="margin:0 0 12px;">The downloadable checklist is not available at the moment. The full guide is free to read on the website: <a href="' . esc_url( $fallback[ $id ][0] ) . '">' . esc_html( $fallback[ $id ][1] ) . '</a>.</p>';
				$html = str_replace( $box, $box . $note, $html );
				$html = str_replace( '<form class="akc-lm-form" data-guide="' . $id . '">', '<form class="akc-lm-form" data-guide="' . $id . '" style="display:none" aria-hidden="true">', $html );
				$html = preg_replace( '#(<div class="akc-lm-form-box" id="akc-lm-form-box-' . $id . '">.*?)<p class="akc-lm-form-heading">.*?</p>#s', '$1', $html, 1 );
			}
		}
		$html = str_replace(
			'We respect your privacy. No spam. Only relevant legal updates.',
			'Your details are used only to send this guide. You do not need to fill this form to download it.',
			$html
		);
		$js = "<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.akc-lm-direct-link');if(!a)return;if(typeof window.gtag==='function'){window.gtag('event','guide_download',{guide:a.getAttribute('data-guide'),page_path:location.pathname,method:'direct'});}},true);</script>";
		$html = str_replace( '</body>', $js . '</body>', $html );
		return $html;
	}
}
add_action( 'template_redirect', function () {
	if ( is_admin() || is_feed() || is_preview() ) {
		return;
	}
	if ( ! preg_match( '#^/free-[a-z0-9-]+-(guide|checklist)/?$#', strtok( $_SERVER['REQUEST_URI'] ?? '', '?' ) ) ) {
		return;
	}
	ob_start( 'akc_guides_min_filter' );
}, 1 );
