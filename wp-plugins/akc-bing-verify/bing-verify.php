<?php
/* AKC: Bing Webmaster Tools site verification (11 Dec 2026). Keep active: Bing re-checks this tag. */
add_action( 'wp_head', function () {
	if ( is_front_page() ) {
		echo '<meta name="msvalidate.01" content="8D20E6A142F1279E687D7C3F90B49619" />' . "\n";
	}
}, 1 );
