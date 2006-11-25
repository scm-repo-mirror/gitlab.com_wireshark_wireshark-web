var init_funcs = new Array();
function init() {
    for (var i = 0; i < init_funcs.length; i++) {
        init_funcs[i]();
    }
}

// From http://www.quirksmode.org/js/findpos.html

function findPos(obj) {
    var curleft = curtop = 0;
    if (obj.offsetParent) {
        curleft = obj.offsetLeft
        curtop = obj.offsetTop
        while (obj = obj.offsetParent) {
            curleft += obj.offsetLeft
            curtop += obj.offsetTop
        }
    }
    return [curleft,curtop];
}

var searchOpen = 0;
function toggleSearch() {
    var searchDiv = document.getElementById("search_popup");
    var searchBtn = document.getElementById("search_button");

    toppos = findPos(searchBtn)[1] - 7;
    searchDiv.style.top = toppos + "px";


    searchDiv.style.top = findpos(searchBtn)[1] - 10;

    if (searchOpen) {
        searchDiv.style.display = '';
        searchBtn.innerHTML = '<u>Search</u> &#171;<p>';
        searchOpen = 0;
    } else {
        searchDiv.style.display = 'none';
        searchBtn.innerHTML = '<u>Search</u> &#187;<p>';
        searchOpen = 1;
    }
}

init_funcs.push(toggleSearch);

