// fill_dl.js
// Requires scripts jQuery + Bootstrap
// Requires variables stable_ver, oldstable_ver, development_ver

//var dl_arrow = '<img src="/image/dlarrow.png">';
var dl_arrow = '<i class="glyphicon glyphicon-download"></i>';

function weighted_random_location() {
  var rand_weight = 0;
  var cur_weight = 0;

  for (i = 0; i < locations.length; i++) {
    rand_weight += locations[i]['weight'];
  }
  rand_weight = Math.floor(rand_weight * Math.random());

  for (i = 0; i < locations.length; i++) {
    cur_weight += locations[i]['weight'];

    if (cur_weight > rand_weight) {
      break;
    }
  }

  return locations[i];
}

function name_sort(a, b) {
    return ( a.name.toLowerCase() > b.name.toLowerCase() );
}
function fill_mirrors(stable_ver, oldstable_ver, development_ver) {
    var mirrorContent = '';
    var wr_loc = weighted_random_location();

    if (locations.length < 1) {
        return;
    }

    var exe_url = wr_loc['url'] + '/win32/Wireshark-win32-' + stable_ver + '.exe';
    var exe64_url = wr_loc['url'] + '/win64/Wireshark-win64-' + stable_ver + '.exe';
    var u3p_url = wr_loc['url'] + '/win32/Wireshark-' + stable_ver + '.u3p';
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

    // Windows u3p on download page
    var el = document.getElementById('fill_dl_winu3p');
    if (el) {
        el.href = u3p_url;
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
                locations[i]['name'] + '</a></li>';

        }
        el.innerHTML = mirrorContent;
    }
}

// Figure out the client platform
// http://msdn.microsoft.com/en-us/library/ms537503.aspx
// http://www.useragentstring.com
// http://www.tech-archive.net/Archive/Scripting/microsoft.public.scripting.jscript/2004-11/0404.html
// http://owenbrady.net/browsercaps/default.aspx
// http://blogs.msdn.com/askie/archive/2007/05/11/understanding-the-ie-user-agent-string.aspx
// Chrome Windows 7 64 UA:  Mozilla/5.0 (Windows; U; Windows NT 6.0; en-US) AppleWebKit/532.0 (KHTML, like Gecko) Chrome/3.0.195.33 Safari/532.0
// Chrome Windows XP 32 UA: Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US) AppleWebKit/532.0 (KHTML, like Gecko) Chrome/3.0.195.33 Safari/532.0
// FF Windows 7 64 UA:  Mozilla/5.0 (Windows; U; Windows NT 6.1; en-US; rv:1.9.1.4) Gecko/20091016 Firefox/3.5.4
// FF Windows XP 32 UA: Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.9.0.15) Gecko/2009101601 Firefox/3.0.15 (.NET CLR 3.5.30729)
var platform = 'Unknown';
function find_platform() {
  ua = navigator.userAgent;

  if (ua.search(/Win64; x64;/i) >= 0 || ua.search(/WOW64/i) >= 0) {
    platform = 'win64';
  } else if (ua.search(/Intel Mac OS X 10.[6789]/i) >= 0) {
    platform = 'macintel64';
  } else if (navigator.platform) {
    platform = navigator.platform.toLowerCase();
  }
};

function rand_sort(a, b) {
    return ( (Math.random() * b["weight"]) - (Math.random() * a["weight"]) );
}

function fill_dl_box(stable_ver, oldstable_ver, development_ver) {
    // Download page menu tree
    var dl_tree = {
      'stable_rel': {
        'name': 'Stable Release (' + stable_ver + ')',
        'add_prefix': true,
        'tbcontent': {
          'win64': {
            'name': 'Windows Installer (64-bit)',
            'url': '/win64/Wireshark-win64-' + stable_ver + '.exe'
          },
          'win32': {
            'name': 'Windows Installer (32-bit)',
            'url': '/win32/Wireshark-win32-' + stable_ver + '.exe'
          },
          'win32u3p': {
            'name': 'Windows U3 (32-bit)',
            'url': '/win32/Wireshark-' + stable_ver + '.u3p'
          },
          'win32papps': {
            'name': 'Windows PortableApps (32-bit)',
            'url': '/win32/WiresharkPortable-' + stable_ver + '.paf.exe'
          },

          'macintel64': {
            'name': 'OS X 10.6 and later Intel 64-bit .dmg',
            'url': '/osx/Wireshark ' + stable_ver + ' Intel 64.dmg'
          },
          'macintel': {
            'name': 'OS X 10.5 and later Intel 32-bit .dmg',
            'url': '/osx/Wireshark ' + stable_ver + ' Intel 32.dmg'
          },
          'macppc': {
            'name': 'OS X 10.5 and later PPC 32-bit .dmg',
            'url': '/osx/Wireshark ' + stable_ver + ' PPC 32.dmg'
          },

          'source': {
            'name': 'Source Code',
            'url': '/src/wireshark-' + stable_ver + '.tar.bz2'
          }
        }
      },

      'oldstable_rel': {
        'name': 'Old Stable Release (' + oldstable_ver + ')',
        'add_prefix': true,
        'tbcontent': {
          'win64': {
            'name': 'Windows Installer (64-bit)',
            'url': '/win64/wireshark-win64-' + oldstable_ver + '.exe'
          },
          'win32': {
            'name': 'Windows Installer (32-bit)',
            'url': '/win32/wireshark-win32-' + oldstable_ver + '.exe'
          },
          'win32u3p': {
            'name': 'Windows U3 (32-bit)',
            'url': '/win32/wireshark-' + oldstable_ver + '.u3p'
          },
          'win32papps': {
            'name': 'Windows PortableApps (32-bit)',
            'url': '/win32/WiresharkPortable-' + oldstable_ver + '.paf.exe'
          },

          'macintel64': {
            'name': 'OS X 10.6 and later Intel 64-bit .dmg',
            'url': '/osx/Wireshark ' + oldstable_ver + ' Intel 64.dmg'
          },
          'macintel': {
            'name': 'OS X 10.5 and later Intel 32-bit .dmg',
            'url': '/osx/Wireshark ' + oldstable_ver + ' Intel 32.dmg'
          },
          'macppc': {
            'name': 'OS X 10.5 and later PPC 32-bit .dmg',
            'url': '/osx/Wireshark ' + oldstable_ver + ' PPC 32.dmg'
          },

          'source': {
            'name': 'Source Code',
            'url': '/src/wireshark-' + oldstable_ver + '.tar.bz2'
          }
        }
      },

      'development_rel': {
        'name':   'Development Release (' + development_ver + ')',
        'add_prefix': true,
        'tbcontent': {
          'win64': {
            'name': 'Windows Installer (64-bit)',
            'url': '/win64/Wireshark-win64-' + development_ver + '.exe'
          },
          'win32': {
            'name': 'Windows Installer (32-bit)',
            'url': '/win32/Wireshark-win32-' + development_ver + '.exe'
          },
          'win32u3p': {
            'name': 'Windows U3',
            'url': '/win32/Wireshark-' + development_ver + '.u3p'
          },
          'win32papps': {
            'name': 'Windows PortableApps',
            'url': '/win32/WiresharkPortable-' + development_ver + '.paf.exe'
          },

          'macintel64': {
            'name': 'OS X 10.6 and later Intel 64-bit .dmg',
            'url': '/osx/Wireshark ' + development_ver + ' Intel 64.dmg'
          },
          'macintel': {
            'name': 'OS X 10.5 and later Intel 32-bit .dmg',
            'url': '/osx/Wireshark ' + development_ver + ' Intel 32.dmg'
          },
          'macppc': {
            'name': 'OS X 10.5 and later PPC 32-bit .dmg',
            'url': '/osx/Wireshark ' + development_ver + ' PPC 32.dmg'
          },

          'source': {
            'name': 'Source Code',
            'url': '/src/wireshark-' + development_ver + '.tar.bz2'
          }
        }
      },

      'documentation': {
        'name':   'Documentation',
        'add_prefix': false,
        'tbcontent': {
          'wsug_html_multi': {
            'name': 'Online (Multiple Pages)',
            'url': '/docs/wsug_html_chunked/'
          },
          'wsug_html_single': {
            'name': 'Online (Single Page)',
            'url': '/docs/wsug_html/'
          },
          'wsug_pdf_us': {
            'name': 'U.S. PDF',
            'url': '/download/docs/user-guide-us.pdf'
          },
          'wsug_pdf_a4': {
            'name': 'A4 PDF',
            'url': '/download/docs/user-guide-a4.pdf'
          },
          'wsug_chm': {
            'name': 'Windows HTML Help',
            'url': '/download/docs/user-guide.chm'
          },
          'all': {
            'name': 'All Documentation',
            'url': '/docs/'
          }
        }
      }
    };

    locations.sort(rand_sort);
    url_pfx = locations[0]['url'];

    var acc_html = '';
    var acc_in = ' in';
    // Arrows:
    // Triangle: 25b6 / 25c0
    // Small triangle: 25b8 / 25c2
    // Pointer: 25ba / 25c4
    var left_arrow;
    var right_arrow;
    var bold_o;
    var bold_c;
    var activate_header = 0;

    if (document.location.hash == "#oldstable_release") {
        activate_header = 1;
    } else if (document.location.hash == "#development_release") {
        activate_header = 2;
    } else if (document.location.hash == "#documentation") {
        activate_header = 3;
    }

    acc_html += '<div class="accordion" id="dl_accordion">\n';
    $.each(dl_tree, function(acc_key, acc_val){
        var acc_id = 'accordion_' + acc_key;
        var prefix = '';
        if (acc_val.add_prefix) {
          prefix = url_pfx;
        }
        acc_html += '  <div class="accordion-group">\n';
        acc_html += '    <div class="accordion-heading">\n';
        acc_html += '      <a class="accordion-toggle" data-parent="#dl_accordion" data-toggle="collapse" href="#' + acc_key + '"><h1>' + acc_val.name +'</h1></a>';
        acc_html += '    </div>\n';
        acc_html += '    <div class="accordion-body collapse' + acc_in + '" id="' + acc_key + '">\n';
        acc_html += '      <div class="accordion-inner">\n';

        acc_html += '  <table>\n';
        $.each(acc_val.tbcontent, function(tc_key, tc_val){
            var url_path = tc_val.url;
            if (prefix.toLowerCase().match('sourceforge')) {
              url_path = tc_val.url.replace(/^\/[a-z0-9]+\//i, '/');
            }
            if (tc_key == platform) {
                //left_arrow = '&#x25ba;';
                //right_arrow = '&#x25c4;';
                left_arrow = dl_arrow;
                //right_arrow = '&#x25c4;';
                bold_o = '<h2>';
                bold_c = '</h2>';
            } else {
                left_arrow = ' ';
                right_arrow = ' ';
                bold_o = '';
                bold_c = ''
            }
            acc_html += '    <tr>\n';
            acc_html += '      <td class="dl_arrow">' + bold_o + left_arrow + bold_c + '</td>\n';
            acc_html += '      <td>' + bold_o + '<a class="dl_link" href="' + prefix + url_path + '">' +
                tc_val.name + '</a>' + bold_c + '</td>\n';
            //acc_html += '      <td class="dl_arrow">' + right_arrow + '</td>\n';
            acc_html += '    </tr>\n';
            if (platform == tc_key) {
                sel_id = platform;
            }
        });
        acc_html += '  </table>\n';
        acc_html += '  </li>\n';

        acc_html += '      </div>\n';
        acc_html += '    </div>\n';
        acc_html += '  </div>\n';
        acc_in = '';
    });
    acc_html += '</div>\n';

    $("#dl_box").html(acc_html);
    $("#dl_accordion").accordion({
        active: false,
        header: 'h3',
        navigation: true
        });
    $("#dl_accordion").accordion("activate", activate_header);
};

function fill_dl_mirrors() {
  var mirr_html = '<ul>\n';
  locations.sort(name_sort);
  $.each(locations, function(loc) {
    mirr_html += '<li><a href="' + locations[loc].url + '">' + locations[loc].name + '</a></li>';
  });
  mirr_html += '</ul>\n';
  $("#dl_mirrors").html(mirr_html);
};

// ...and away we go!
$(document).ready(function(){
  find_platform();
});
