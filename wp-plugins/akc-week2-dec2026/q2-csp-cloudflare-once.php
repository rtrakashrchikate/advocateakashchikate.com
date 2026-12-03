/* One-time (Dec 2026, Q2): allow the Cloudflare Web Analytics beacon in W3TC's CSP. Deactivate after it runs. */
add_action( 'init', function () {
	if ( get_option( 'akc_csp_cf_done_202612' ) || ! class_exists( '\W3TC\Dispatcher' ) ) {
		return;
	}
	try {
		$c   = \W3TC\Dispatcher::config();
		$add = array(
			'browsercache.security.csp.script'  => 'https://static.cloudflareinsights.com',
			'browsercache.security.csp.connect' => 'https://cloudflareinsights.com',
		);
		$log = array();
		foreach ( $add as $key => $hosts ) {
			$cur   = trim( (string) $c->get_string( $key ) );
			$parts = preg_split( '/\s+/', $cur, -1, PREG_SPLIT_NO_EMPTY );
			foreach ( preg_split( '/\s+/', $hosts ) as $h ) {
				if ( ! in_array( $h, $parts, true ) ) { $parts[] = $h; }
			}
			$c->set( $key, implode( ' ', $parts ) );
			$log[ $key ] = array( 'before' => $cur, 'after' => implode( ' ', $parts ) );
		}
		$c->save();
		try {
			\W3TC\Dispatcher::component( 'Root_Environment' )->fix_in_wpadmin( $c, true );
			$log['rules'] = 'regenerated';
		} catch ( \Throwable $e ) {
			$log['rules'] = 'error: ' . $e->getMessage();
		}
		if ( function_exists( 'w3tc_flush_all' ) ) { w3tc_flush_all(); }
		update_option( 'akc_csp_cf_done_202612', $log, false );
	} catch ( \Throwable $e ) {
		update_option( 'akc_csp_cf_done_202612', array( 'error' => $e->getMessage() ), false );
	}
}, 99 );
