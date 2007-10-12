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
    var nav = document.getElementById('help_list');

    var li_tags = nav.getElementsByTagName('li');
    for (var i = 0; i < li_tags.length; i++) {
        li_tags[i].onmouseover = hlMouseGoesOver;
        li_tags[i].onmouseout = hlMouseGoesOut;
    }

    var a_tags = nav.getElementsByTagName('a');
    for (var i = 0; i < a_tags.length;i++) {
        a_tags[i].onmouseover = hlMouseGoesOver;
        a_tags[i].onmouseout = hlMouseGoesOut;
    }
}

function hlMouseGoesOver() {
    if (this.tagName == 'LI') {
        this.style.backgroundImage = 'url(../image/help.bg.on.png)';
    } else { // A
        this.style.backgroundImage = 'url(../image/arrow.on.png)';
    }
}

function hlMouseGoesOut() {
    if (this.tagName == 'LI') {
        delete this.style.backgroundImage;
    } else { // A
        this.style.backgroundImage = 'url(../image/arrow.on.png)';
    }
}

init_funcs.push(hlInit);
