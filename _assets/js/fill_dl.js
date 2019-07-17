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
function fill_mirrors(stable_ver, oldstable_ver, development_ver) {
    var mirrorContent = '';

    if (locations.length < 1) {
        return;
    }

    var exe_url = wr_loc['url'] + '/win32/Wireshark-win32-' + stable_ver + '.exe';
    var exe64_url = wr_loc['url'] + '/win64/Wireshark-win64-' + stable_ver + '.exe';
    var paf_url = wr_loc['url'] + '/win32/WiresharkPortable-' + stable_ver + '.paf.exe';
    var loc_name = dl_arrow + ' ' + wr_loc['name'];

    // Download link on front page
    var el = document.getElementById('fill_dl_fp');
    if (el) {
        el.href = exe_url;
    }

    // Icon on front page
    var el = document.getElementById('fill_icon_fp');
    if (el) {
        el.href = exe_url;
    }

    // Left menu link on all pages
    var el = document.getElementById('fill_dl_lm');
    if (el) {
        el.href = exe_url;
    }

    // Windows exe on download page
    var el = document.getElementById('fill_dl_winexe');
    if (el) {
        el.href = exe_url;
        el.innerHTML = loc_name;
    }

    // Windows64 exe on download page
    var el = document.getElementById('fill_dl_win64exe');
    if (el) {
        el.href = exe64_url;
        el.innerHTML = loc_name;
    }

    // Windows paf on download page
    var el = document.getElementById('fill_dl_winpaf');
    if (el) {
        el.href = paf_url;
        el.innerHTML = loc_name;
    }

    // Windows download list on download page
    var el = document.getElementById('fill_dl_full');
    if (el) {
        for (i = 0; i < locations.length; i++) {
            mirrorContent += '<li><a href="' + locations[i]['url'] + '">' +
                locations[i]['name'] + '</a></li>\n';

        }
        el.innerHTML = mirrorContent;
    }
}

// Figure out the client platform. MUST be called before other functions.
// http://msdn.microsoft.com/en-us/library/ms537503.aspx
// http://www.useragentstring.com
// http://www.tech-archive.net/Archive/Scripting/microsoft.public.scripting.jscript/2004-11/0404.html
// http://owenbrady.net/browsercaps/default.aspx
// http://blogs.msdn.com/askie/archive/2007/05/11/understanding-the-ie-user-agent-string.aspx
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

  if (ua.search(/Win64[; ]+x64/i) >= 0 || ua.search(/WOW64/i) >= 0) {
    platform = 'win64';
  } else if (ua.search(/Intel Mac OS X 10.([6-9]|1[0-9])/i) >= 0) {
    platform = 'macintel64'; // We can switch to 'macintel' after 2.0.x is EOLed.
  } else if (navigator.platform) {
    platform = navigator.platform.toLowerCase();
  }
  fill_dl_nitialized = true;
};

function update_dl_elements(selector, url_pfx) {
  init_fill_dl();

  var re = new RegExp(url_pfx, 'gm');
  $(selector).each(function() {
    var pre_html = $(this).html();
    var post_html = pre_html.replace(re, wr_loc['url']);
    $(this).html(post_html);

    var platform_selector = ".dl_arrow#" + platform;
    if ($(platform_selector).length) {
      $(platform_selector).html(dl_arrow);
    }
  });
}

function fill_dl_mirrors() {
  init_fill_dl();

  var mirr_html = '<ul class="item-list">\n';
  locations.sort(name_sort);
  $.each(locations, function(loc) {
    mirr_html += '<li><a href="' + locations[loc].url + '">' + locations[loc].name + '</a></li>';
  });
  mirr_html += '</ul>\n';
  $("#dl_mirrors").html(mirr_html);
};
