// http://stackoverflow.com/questions/6274339/how-can-i-shuffle-an-array-in-javascript
Array.prototype.shuffle = function () {
    for (var i = this.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var tmp = this[i];
        this[i] = this[j];
        this[j] = tmp;
    }

    return this;
}



$(document).ready(function(){
    var ad_links = [
        '<a href="http://www.riverbed.com/us/products/cascade/cascade_pilot.php?70140000000TSy4" title="Learn more about Riverbed Cascade Pilot"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-cascade-pilot-learn.jpg" width="160" height="600" alt="Riverbed Cascade Pilot: Take Wireshark to the Next Level - Advanced Triggers and Alerts; Web and VoIP Analytics; Long-Term Trending and Forensics; Deep Packet Analysis with Wireshark" /></a>',
        '<a href="http://www.riverbed.com/us/products/cascade/cascade_pilot_personal_edition.php?70140000000TSxz" title="Learn more About Riverbed Cascade Pilot Personal Edition"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-cascade-pilot-pe-learn.jpg" width="160" height="600" alt="Riverbed Cascade Pilot Personal Edition: Take Wireshark to the Next Level - Advanced Triggers and Alerts; Web and VoIP Analytics; Long-Term Trending and Forensics; Deep Packet Analysis with Wireshark" /></a>',
        '<a href="http://www.riverbed.com/us/contact/cascade-pilot-30-day-trial.php?70140000000TSpC" title="Riverbed Cascade Pilot Free 30-Day Trial"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-cascade-pilot.jpg" width="160" height="600" alt="Riverbed Cascade Pilot: Take Wireshark to the Next Level - Advanced Triggers and Alerts; Web and VoIP Analytics; Long-Term Trending and Forensics; Deep Packet Analysis with Wireshark" /></a>',
        '<a href="http://www.riverbed.com/us/contact/cascade-pilot-pe-10-day-trial.php?70140000000TSpH" title="Riverbed Cascade Pilot Personal Edition Free 10-Day Trial"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-cascade-pilot-pe.jpg" width="160" height="600" alt="Riverbed Cascade Pilot Personal Edition: Take Wireshark to the Next Level - Advanced Triggers and Alerts; Web and VoIP Analytics; Long-Term Trending and Forensics; Deep Packet Analysis with Wireshark" /></a>',
        '<a href="http://www.riverbed.com/us/products/cascade/airpcap.php?70140000000TSpR" title="Learn more about AirPcap"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-airpcap.jpg" alt="Riverbed AirPcap: Complete Visibility of Your Wireless Networks; Multi-Channel, Aggregated Analysis; Portable and Versatile; Easy to Setup and Easy to Use; Ready to Power Your Application" width="160" height="600" /></a>',
        '<a href="http://www.riverbed.com/us/products/cascade/turbocap.php?70140000000TSpM" title="Learn more about TurboCap"><img src="http://i.ws.static.wireshark.net/ads/ad160x600-2011-06-turbocap.jpg" width="160" height="600" alt="Riverbed TurboCap: Full-Speed GbE Capture; Port Aggregation; Pass-thru Mode; Aggregating Tap; Full-Speed GbE Injection; Exported Interfaces; TurboCap API Developer\'s Pack" /></a>',
    ];
    ad_links.shufffle();

    $('#ad160x600').html(ad_links.join('</br>'));
});

$('#ad160x600').cycle({
    height:    600,
    width:     160,
    pause:       1,
    timeout:  9000,
    speed:     850,
});
