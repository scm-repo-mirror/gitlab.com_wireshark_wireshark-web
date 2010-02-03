var __ipv6wwwtest_site = "wireshark.org";					// Textual description of your site, must be OK in a URL
var __ipv6wwwtest_timeoutMsec = 7000;					// Timeout for 'final' result message in milliseconds
var __ipv6wwwtest_hostSuffix = ".wireshark.org/image";		// Suffix to go on the IMG hostnames
var __ipv6wwwtest_stopAtTimeout = true;					// Whether to stop when the timeout is reached or not

var __ipv6wwwtest_pageLoadTime;
var __ipv6wwwtest_timeout = false;
var __ipv6wwwtest_ipv4LoadTime = false;
var __ipv6wwwtest_ipv6LoadTime = false;
var __ipv6wwwtest_ipv6and4LoadTime = false;
var __ipv6wwwtest_id = Math.floor(Math.random()*Math.pow(2,31));

function __ipv6wwwtest_startTest() {
	__ipv6wwwtest_pageLoadTime = new Date();
	document.getElementById("__ipv6wwwtest_ipv4Img").src = "http://ipv4" + __ipv6wwwtest_hostSuffix +"/ipv4.gif?site=" + __ipv6wwwtest_site + "&id=" + __ipv6wwwtest_id;
	document.getElementById("__ipv6wwwtest_ipv6Img").src = "http://ipv6" + __ipv6wwwtest_hostSuffix +"/ipv6.gif?site=" + __ipv6wwwtest_site + "&id=" + __ipv6wwwtest_id;
	document.getElementById("__ipv6wwwtest_ipv6and4Img").src = "http://wiki.wireshark.org/mm/image/ipv6and4.gif?site=" + __ipv6wwwtest_site + "&id=" + __ipv6wwwtest_id;
}

function __ipv6wwwtest_sendResults(stage) {
	document.getElementById("__ipv6wwwtest_resultsImg").src = "/image/ipv6_test_results.gif?site=" + __ipv6wwwtest_site + "&id=" + __ipv6wwwtest_id + "&stage=" + stage + "&timeout=" + __ipv6wwwtest_timeoutMsec + "&stop_at_timeout=" + __ipv6wwwtest_stopAtTimeout + "&ipv4=" + __ipv6wwwtest_getLoadTime(__ipv6wwwtest_ipv4LoadTime) + "&ipv6=" + __ipv6wwwtest_getLoadTime(__ipv6wwwtest_ipv6LoadTime) + "&ipv6and4=" + __ipv6wwwtest_getLoadTime(__ipv6wwwtest_ipv6and4LoadTime);
};

function __ipv6wwwtest_getLoadTime(item) {
	if (item == false) {
		return "NaN";
	} else {
		return (item.getTime() - __ipv6wwwtest_pageLoadTime.getTime());
	}
}

function __ipv6wwwtest_checkFinished() {
	if ( (! __ipv6wwwtest_ipv6LoadTime) || (! __ipv6wwwtest_ipv4LoadTime) || (! __ipv6wwwtest_ipv6and4LoadTime)) {
		if (!__ipv6wwwtest_timeout) {
			__ipv6wwwtest_timeout = window.setTimeout('__ipv6wwwtest_sendFinalResults()',__ipv6wwwtest_timeoutMsec);
		}
		__ipv6wwwtest_sendResults('partial');
	} else {
		__ipv6wwwtest_sendFinalResults();
	}
}

function __ipv6wwwtest_sendFinalResults() {
	if (__ipv6wwwtest_timeout) {
		window.clearTimeout(__ipv6wwwtest_timeout);
	}
	__ipv6wwwtest_sendResults('final');
	
	if (__ipv6wwwtest_stopAtTimeout) {
		document.getElementById("__ipv6wwwtest_ipv4Img").src = "";
		document.getElementById("__ipv6wwwtest_ipv6Img").src = "";
		document.getElementById("__ipv6wwwtest_ipv6and4Img").src = "";
	}
}

__ipv6wwwtest_startTest();
