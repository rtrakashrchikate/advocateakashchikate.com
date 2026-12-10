<?php
/**
 * AKC 301 redirects (3 Dec 2026). Each old post was merged into the new URL and set to draft.
 * Owner approvals: "Keep today's, retire 30 Nov"; default bail "Keep today's"; FIR quashing
 * "Keep today's, retire old"; Section 35 "Merge into practice page".
 * Undo: remove the line (or deactivate this snippet) and publish the old post again.
 */
add_action( 'template_redirect', function () {
	$map = array(
		'bail-or-anticipatory-bail-which-to-apply-after-fir' => '/which-bail-should-i-apply-for-after-an-fir-is-filed/', // post 3221 -> 3265
		'default-bail-167-crpc-bnss-chargesheet-deadline'    => '/default-bail-bnss-section-187/',                        // post 2605 -> 3295
		'fir-quashing-bombay-high-court-pune'                => '/quash-fir-india/',                                      // post 2586 -> 3285
		'how-should-i-reply-to-a-section-35-bnss-notice'     => '/practice-areas/police-notice-section-35-bnss/',         // post 3280 -> practice 2906
		'bail-after-arrest-pune-guide'                       => '/which-bail-should-i-apply-for-after-an-fir-is-filed/', // post 2594 -> 3265 (10 Dec 2026, owner: "Yes")
		'498a-domestic-violence-defence-pune'                => '/practice-areas/498a-domestic-violence-defence/',        // post 2588 -> practice 2571 (10 Dec 2026, owner: "Yes")
	);
	$path = trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' );
	if ( isset( $map[ $path ] ) ) {
		wp_safe_redirect( home_url( $map[ $path ] ), 301, 'AKC' );
		exit;
	}
}, 1 );
