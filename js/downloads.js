var dlUrls = {'exe': '', 'u3p': '', 'full': ''};
var winDlContent = '';

function randSort(a, b) {
    return ( (Math.random() * b["weight"]) - (Math.random() * a["weight"]) );
}

function fillTag(loc, file, showarrow) {
    var arrowimg = '';
    if (showarrow) {
        arrowimg = '<img src="/image/dlarrow.png"> ';
    }
    return '<li>' + arrowimg + '<a href="' + loc["url"] + file + '">' +
        loc["name"] + '</a>\n';
}


function fillDownloads() {
    if (locations.length < 1) {
        return;
    }

    locations.sort(randSort);

    dlUrls['exe'] = locations[0] + '/wireshark-setup-<wireshark:stable-version-win32>.exe';
    dlUrls['u3p'] = locations[0] + '/wireshark-<wireshark:stable-version>.u3p';
    dlUrls['full'] = locations[0];

    for (i = 0; i < locations.length; i++) {
        winDlContent += fillTag(locations[i], '', false);
    }

    // dlContent += '<li><href url="http://www.wireshark.org/download/win32" name="Main Site (us)">\n';
    // fullDiv.innerHTML = full;
}

init_funcs.push(fillDownloads);

