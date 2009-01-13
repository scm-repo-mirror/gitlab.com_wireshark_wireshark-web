var dl_tree = {
  'DEFAULT': {
    'name': 'Stable Release',
    'level2': {
      'DEFAULT': {
        'name': 'Windows Installer',
        'url': '/downloads/win32',
      },
      'win32u3p': {
        'name': 'Windows U3',
        'url': '/downloads/win32',
      },
      'win32papps': {
        'name': 'Windows PortableApps',
        'url': '/downloads/win32',
      },
      'macintel': {
        'name': 'OS X Intel .dmg',
        'url': '/downloads/osx',
      },
      'source': {
        'name': 'Source Code',
        'url': '/downloads/source',
      },
    }
  },

  'development_rel': {
    'name':   "Development Release",
    'level2': {
      'DEFAULT': {
        'name': 'Windows Installer',
        'url': '/downloads/win32',
      },
      'win32u3p': {
        'name': 'Windows U3',
        'url': '/downloads/win32',
      },
      'win32papps': {
        'name': 'Windows PortableApps',
        'url': '/downloads/win32',
      },
      'macintel': {
        'name': 'OS X Intel',
        'url': '/downloads/osx',
      },
      'macppc': {
        'name': 'OS X PPC',
        'url': '/downloads/osx',
      },
      'source': {
        'name': 'Source Code',
        'url': '/downloads/source',
      },
    }
  },

  'documentation': {
    'name':   'Documentation',
    'level2': {
      'DEFAULT': {
        'name': 'User\'s Guide, multiple pages',
        'url': '/docs/wsug_html_chunked',
      },
      'wsug_html_single': {
        'name': 'User\'s Guide, single page',
        'url': '/docs/wsug_html',
      },
      'wsug_pdf_us': {
        'name': 'User\'s Guide, U.S. PDF',
        'url': '/docs/user-guide-us.pdf',
      },
      'wsug_pdf_a4': {
        'name': 'User\'s Guide, A4 PDF',
        'url': '/docs/user-guide-a4.pdf',
      },
      'wsug_chm': {
        'name': 'User\'s Guide, HTML Help',
        'url': '/docs/user-guide.chm',
      },
      'all': {
        'name': 'All Documentation',
        'url': '/docs/',
      },
    }
  },
};

// The client platform
// http://msdn.microsoft.com/en-us/library/ms537503.aspx
// http://www.useragentstring.com
// http://www.tech-archive.net/Archive/Scripting/microsoft.public.scripting.jscript/2004-11/0404.html
var platform = 'Unknown';
function find_platform() {
  if ('platform' in navigator) {
    platform = navigator.platform.toLowerCase();
  }
  // XXX - Win64 requires more work.
};
var l2list;
var sel_id2;
//var rarrow2_html = '&#x25c0;';
var rarrow2_html = '<img src="image/dlarrow.png"';

// Today's IE workaround is brought to you by the words "ClearType" and "filter."
// http://blog.bmn.name/2008/03/jquery-fadeinfadeout-ie-cleartype-glitch/
(function($) {
  $.fn.wsFadeIn = function(speed, callback) {
    $(this).fadeIn(speed, function() {
      if(jQuery.browser.msie)
        $(this).get(0).style.removeAttribute('filter');
      if(callback != undefined)
        callback();
    });
  };
  $.fn.wsFadeOut = function(speed, callback) {
    $(this).fadeOut(speed, function() {
      if(jQuery.browser.msie)
        $(this).get(0).style.removeAttribute('filter');
      if(callback != undefined)
        callback();
    });
  };
})(jQuery);

function fill_l1() {
  var l1list = '<table>\n';
  $.each(dl_tree, function(l1key, l1val){
    l1list += '<tr>\n';
    l1list += '  <td class="dl_arrow1" id="' + l1key + '_larrow1"> </td>\n';
    l1list += '  <td><div class="dl_level1_link" id="' + l1key + '">' + l1val.name + '</div></td>\n';
    l1list += '  <td class="dl_arrow1" id="' + l1key + '_rarrow1"> </td>\n';
    l1list += '</tr>\n';
  });
  l1list += '</table>\n';
  $("#dl_level1").html(l1list);
};

function update_l2() {
  $("#dl_level2").html(l2list);
  $('#' + sel_id2 + '_rarrow2').html(rarrow2_html);
}

function select_l1(item) {
  var sel_id1 = 'DEFAULT';
  $.each(dl_tree, function(l1key, l1val){
    if (item == l1key) {
      sel_id1 = item;
    }
    $('#' + l1key + '_larrow1').text('');
    $('#' + l1key + '_rarrow1').text('');
  });
    
  // Arrows:
  // Triangle: 25b6 / 25c0
  // Small triangle: 25b8 / 25c2
  // Pointer: 25ba / 25c4
  $('#' + sel_id1 + '_larrow1').html('&#x25ba;');
  $('#' + sel_id1 + '_rarrow1').html('&#x25c4;');
  
  // Fill in level2
  sel_id2 = 'DEFAULT';
  l2list = '<table>\n';
  $.each(dl_tree[sel_id1].level2, function(l2key, l2val) {
    l2list += '<tr>\n';
    l2list += '  <td><div class="dl_level2_link"><a href="' + l2val.url + '">' + l2val.name + '</a></div></td>\n';
    l2list += '  <td class="dl_arrow2" id="' + l2key + '_rarrow2"> </td>\n';
    l2list += '</tr>\n';
    if (platform == l2key) {
      sel_id2 = platform;
    }
  });  
  l2list += '</table>\n';

  $("#dl_level2").wsFadeOut(100, update_l2);
  $("#dl_level2").wsFadeIn(200);
};

// The browser handles click_l2.

$(document).ready(function(){
  find_platform();
  
  fill_l1();
  select_l1();

  $('#dl_box').css({'display': 'block'});

  $(".dl_level1_link,.dl_level2_link").hover(
    function(){
      $(this).addClass('dl_hover');
      $(this).wsFadeOut(100);
      $(this).wsFadeIn(200);
    },
    function(){
      $(this).removeClass('dl_hover');
    }
  );

  $(".dl_level1_link").click(
    function(){
      select_l1(this.id);
    }
  );

});