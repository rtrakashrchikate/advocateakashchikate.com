<?php
/**
 * AKC 301 redirect (3 Dec 2026, owner approval "Keep today's, retire 30 Nov").
 * Post 3221 (/bail-or-anticipatory-bail-which-to-apply-after-fir/) was merged into
 * post 3265 (/which-bail-should-i-apply-for-after-an-fir-is-filed/) and set to draft.
 * Undo: deactivate this snippet and publish post 3221 again.
 */
add_action( 'template_redirect', function () {
	$path = trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' );
	if ( 'bail-or-anticipatory-bail-which-to-apply-after-fir' === $path ) {
		wp_safe_redirect( home_url( '/which-bail-should-i-apply-for-after-an-fir-is-filed/' ), 301, 'AKC' );
		exit;
	}
}, 1 );
