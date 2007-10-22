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
var topPos = 0;
function toggleSearch() {
    var searchDiv = document.getElementById("search_popup");
    var searchBtn = document.getElementById("search_button");

    if (!searchDiv || !searchBtn) {
        return;
    }

    // Do this once; Firefox returns a different value for subsequent
    // calls.
    if (topPos < 1) {
	topPos = findPos(searchBtn)[1] - 10;
	searchDiv.style.top = topPos + "px";
    }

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


// From http://www.quirksmode.org/js/mouseov.html
var W3CDOM = (document.createElement && document.getElementsByTagName);

var hlMouseOvers = new Array();
var hlMouseOuts = new Array();

function hlInit() {
    if (!W3CDOM) return;
    var left_menu = document.getElementById('left_menu');
    if (!left_menu) return;

    var li_tags = left_menu.getElementsByTagName('li');
    for (var i = 0; i < li_tags.length; i++) {
        li_tags[i].onmouseover = hlMouseGoesOver;
        li_tags[i].onmouseout = hlMouseGoesOut;
        li_tags[i].onclick = hlMouseGoesClick;

        li_tags[i].style.cursor = 'pointer';
    }

}

function hlMouseGoesOver() {
    this.style.backgroundImage = 'url(/image/arrow.on.png)';
}

function hlMouseGoesOut() {
    this.style.backgroundImage = 'url(/image/arrow.png)';
}

function hlMouseGoesClick() {
    var a_tag = this.getElementsByTagName('a')[0];

    if (!a_tag) {
        return;
    }

    window.location.href = a_tag.href;
}


// init_funcs.push(hlInit);
