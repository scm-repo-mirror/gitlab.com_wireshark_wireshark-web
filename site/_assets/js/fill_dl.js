// fill_dl.js
// Requires scripts jQuery + Bootstrap
// Requires variables stable_ver, oldstable_ver, development_ver

var fill_dl_nitialized = false;
//var dl_arrow = '<img src="/image/dlarrow.png">';
//var dl_arrow = '<i class="glyphicon glyphicon-download"></i>';
var dl_arrow = '<i class="fa fa-download"></i>';
var total_weight = 0;
var rand_weight = 0;
var cur_weight = 0;

function weighted_random_location() {

  for (i = 0; i < locations.length; i++) {
    total_weight += locations[i]['weight'];
  }
  rand_weight = Math.floor(total_weight * Math.random());

  for (i = 0; i < locations.length; i++) {
    cur_weight += locations[i]['weight'];

    if (cur_weight > rand_weight) {
      break;
    }
  }

  return locations[i];
}

var wr_loc = weighted_random_location();

function name_sort(a, b) {
    return ( a.name.toLowerCase() > b.name.toLowerCase() );
}

// Figure out the client platform. MUST be called before other functions.
// https://docs.microsoft.com/en-us/previous-versions/windows/internet-explorer/ie-developer/compatibility/ms537503(v=vs.85)
// http://www.useragentstring.com
// https://blogs.msdn.microsoft.com/askie/2007/05/11/understanding-the-ie-user-agent-string/
// https://html.spec.whatwg.org/multipage/system-state.html#dom-navigator-platform
// https://developer.mozilla.org/en-US/docs/Web/API/NavigatorID/platform
// Chrome Windows 7 64 UA:  Mozilla/5.0 (Windows; U; Windows NT 6.0; en-US) AppleWebKit/532.0 (KHTML, like Gecko) Chrome/3.0.195.33 Safari/532.0
// Chrome Windows XP 32 UA: Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US) AppleWebKit/532.0 (KHTML, like Gecko) Chrome/3.0.195.33 Safari/532.0
// FF Windows 7 64 UA:  Mozilla/5.0 (Windows; U; Windows NT 6.1; en-US; rv:1.9.1.4) Gecko/20091016 Firefox/3.5.4
// FF Windows XP 32 UA: Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.9.0.15) Gecko/2009101601 Firefox/3.0.15 (.NET CLR 3.5.30729)
// Safari OS X 10.9: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.76.4 (KHTML, like Gecko) Version/7.0.4 Safari/537.76.4
// Safari OS X 10.10: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10) AppleWebKit/538.37 (KHTML, like Gecko) Version/8.0 Safari/538.37
// Chrome OS X 10.9:Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.114 Safari/537.36
// Chrome OS X 10.10: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.114 Safari/537.36
// Firefox OS X 10.9: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:24.0) Gecko/20100101 Firefox/24.0
// Firefox OS X 10.10: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.10; rv:29.0) Gecko/20100101 Firefox/29.0
// Chrome Windows Server 2008 r2: Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36
var platform = 'Unknown';
function init_fill_dl() {
  if (fill_dl_nitialized) return;

  ua = navigator.userAgent;

  if (
    ua.search(/Win64/i) >= 0 ||
    ua.search(/x64/i) >= 0 ||
    ua.search(/x86.64/i) >= 0 ||
    ua.search(/amd64/i) >= 0 ||
    ua.search(/WOW64/i) >= 0) {
    platform = 'win64';
  } else if (navigator.platform) {
    // Win32 (even on 64-bit Windows), MacIntel
    // or "<machine> <sysname>" such as "Linux x86_64" or "Linux aarch64" (includes Android!)
    platform = navigator.platform.toLowerCase().split(' ')[0];
  }
  fill_dl_nitialized = true;
}

function update_dl_elements(selector, url_pfx) {
  init_fill_dl();

  var re = new RegExp(url_pfx, 'gm');
  var els = document.querySelectorAll(selector);
  Array.prototype.forEach.call(els, function(el) {
    el.innerHTML = el.innerHTML.replace(re, wr_loc['url']);

    var platform_selector = ".dl_arrow.platform-" + platform;
    document.querySelector(platform_selector).innerHTML = dl_arrow;
  });
}

function fill_dl_mirrors() {
  init_fill_dl();

  var mirr_html = '<ul class="item-list">\n';
  locations.sort(name_sort);
  Array.prototype.forEach.call(locations, function(loc) {
    mirr_html += '<li><a href="' + locations[loc].url + '">' + locations[loc].name + '</a></li>';
  });
  mirr_html += '</ul>\n';
  document.querySelectorAll("#dl_mirrors").innerHTML = mirr_html;
}
