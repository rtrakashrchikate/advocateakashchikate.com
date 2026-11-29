<?php
/**
 * AKC post hero fix: on single posts the category label used the blog-card style
 * (position:absolute) and sat on top of the breadcrumb. Puts it back in the flow.
 */
add_action( 'wp_head', function () {
	if ( ! is_singular( 'post' ) ) return;
	echo '<style id="akc-hero-cat-fix">.page-hero .blog-category{position:static;top:auto;left:auto;right:auto;margin:.25rem 0 1rem}</style>' . "\n";
}, 99 );
