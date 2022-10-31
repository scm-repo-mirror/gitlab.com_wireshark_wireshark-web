// Dummy mirrors.js. This is overwritten on the server by a cron job.
var region="na";
var locations=new Array(
	{"name":"Wireshark AS 1 (https, sg)","url":"https://1.as.dl.wireshark.org","weight":1},
	{"name":"Wireshark EU 1 (https, nl)","url":"https://1.eu.dl.wireshark.org","weight":1},
	{"name":"Wireshark NA 1 (https, us)","url":"https://1.na.dl.wireshark.org","weight":10},
	{"name":"Wireshark NA 2 (https, us)","url":"https://2.na.dl.wireshark.org","weight":90}
);