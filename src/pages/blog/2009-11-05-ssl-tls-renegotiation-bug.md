---
title: SSL / TLS Renegotiation Bug
author: Gerald Combs
type: post
date: 2009-11-05T23:17:45+00:00
url: /2009/11/ssl-tls-renegotiation-bug/
categories:
  - Uncategorized

---
Marsh Ray and Steve Dispensa have an [excellent writeup][1] of the recently-discovered renegotiation bug in SSL and TLS. It really is excellent, too. I&#8217;m not just saying so because they provide [a bunch of sample captures][2] showing renegotiation in action or because [Wireshark is prominently featured][3] in their discussion.

In related news, the secure web is no longer secure and civilization will soon collapse.

 [1]: http://extendedsubset.com/?p=8
 [2]: http://extendedsubset.com/renegotiating_tls_20091104_pub.zip
 [3]: http://extendedsubset.com/Renegotiating_TLS.pdf

## Comments

### Comment by Marsh Ray on 2009-11-07 00:09:03 +0000
I could not have done it without Wireshark.

Re: &#8220;In related news, the secure web is no longer secure and civilization will soon collapse.&#8221;

Please note that our research yielded little in support of that theory about civilization!

### Comment by Kelt on 2009-11-18 11:52:43 +0000
I just wanted to say kudos to Marsh and Steve for finding this vulnerability. Now I have to go figure out a workaround for a few 1000 servers until a patch is released. 😉

And I&#8217;d like to point out the obvious statement: Wireshark is awesome. I used to use Ethereal and pcap but switched over to the shark. Keep up the good work guys.