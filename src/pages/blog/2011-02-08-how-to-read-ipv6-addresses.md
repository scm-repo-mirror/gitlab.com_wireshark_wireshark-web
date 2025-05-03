---
title: How To Read IPv6 Addresses
author: Gerald Combs
type: post
date: 2011-02-08T23:53:19+00:00
url: /2011/02/how-to-read-ipv6-addresses/
categories:
  - Info
  - Protocols
tags:
  - ipv6
  - rambling

---
A common complaint about IPv6 is that addresses are &#8220;hard to read&#8221;. If you&#8217;ve been in the networking world any length of time IPv4&#8217;s dotted quad is most likely seared into your brain and clumps of hexadecimal digits of varying lengths can can be hard to wrap your head around. However, those clumps can provide useful information.

Below I&#8217;ll go over some of the address types I&#8217;ve seen and show you what information they provide.<!--more-->

**NOTE**: I&#8217;m not going to explain the basics of IPv6 address formats. Plenty of others have done that elsewhere. [Wikipedia][1] and [RFC 4291][2] are good places to start.

Many of Wireshark&#8217;s web sites have been available over IPv6 for a while and as I&#8217;ve looked through various capture files and server logs patterns have emerged. Most of the addresses in this post are from IPv6 traffic captured in late January 2011. In Wireshark you can view IPv6 addresses via _Statistics→Endpoint List→IPv6_ or _Statistics→Conversation List→IPv6_ or by using the display filter &#8220;ipv6&#8221;.

First let&#8217;s look at the network prefixes that were captured. In my sample capture I see the following /16s (which we&#8217;ll call [chunks][3] for now):

<p style="padding-left: 30px;">
  2001::<br /> 2002::<br /> 2607::<br /> 2620::<br /> 2a01::<br /> fe80::<br /> ff02::
</p>

Most of the traffic in the capture starts with &#8220;2&#8221;. The [prefix 2000::/3 has been assigned for global unicast traffic][4] — that is, traffic you should see on the public internet. Right now you should only see prefixes between 2001::/16 and 2c00::/16 since IANA has only assigned prefixes [in that range][5].

This alone is incredibly useful. A simple regular expression &#8220;[23]&#8230;:&#8221; (a &#8220;2&#8221; or &#8220;3&#8221; followed by three characters followed by a &#8220;:&#8221;) can be used to match public IPv6 traffic. I use this to find IPv6 addresses in Apache access logs.

Wireshark&#8217;s display filter engine doesn&#8217;t support prefix lengths for IPv6 addresses (not yet, at least) but you can use arithmetic comparisons to find public addresses, e.g. &#8220;ipv6.src >= 2000:: && ipv6.src < 4000::&#8221;.

Many prefixes in the assigned range are recognizable:

  * 2002:: — 6to4 traffic. MTUs from these addresses will probably be lower than normal.
  * 2001:470:: — Hurricane Electric. HE provides a popular tunnel broker service, so MTUs from these address will often be lower than normal.
  * 2001:0:: — Teredo tunneling.
  * Organizations with large v6 deployments such as 2001:420 (Cisco) 2001:4860 (Google)

The prefixes outside the global unicast range (fe80:: and ff02::) are link-local and multicast addresses respectively. Both of these are limited to the local network and typically used for ICMPv6 neighbor discovery.

Now let&#8217;s skip over to the last half of the addresses and look at some of the recognizable bits in the host portion:

  * ::5efe:<span style="color: #008000;"><em>xxyy</em></span>:<span style="color: #008000;"><em>zzqq</em></span> — [ISATAP][6]. Yet another tunneling technology. <span style="color: #008000;">xx</span>, <span style="color: #008000;">yy</span>, <span style="color: #008000;">zz</span>, and <span style="color: #008000;">qq</span> represent a tunnelled IPv4 address.
  * ::<span style="color: #008000;"><em>xxyy</em></span>:<span style="color: #008000;"><em>zz</em></span>ff:fe<span style="color: #008000;"><em>qq</em></span>:<span style="color: #008000;"><em>rrss</em></span> — [SLAAC][7]. This is the machine&#8217;s MAC address (<span style="color: #008000;">xx</span>:<span style="color: #008000;">yy</span>:<span style="color: #008000;">zz</span>:<span style="color: #008000;">qq</span>:<span style="color: #008000;">rr</span>:<span style="color: #008000;">ss</span>) with &#8220;ff:fe&#8221; shoved in the middle.
  * ::_random digits_ — A [SLAAC][7] privacy extension address.

There are two things of note about these last two. Windows has SLAAC privacy extensions enabled by default, while other operating systems (particularly Linux and OS X) don&#8217;t. You can often tell machine&#8217;s OS by looking at the host portion its IPv6 address. Furthermore, one of the big complaints about IPv6 (big hairy addresses) is actually a feature.

Now take a look at the following addresses. Notice anything unusual?

<p style="padding-left: 30px;">
  2620:12::5<br /> 2001:4860:8004::68<br /> 2001:420:80:1::5
</p>

Compared to the formats above they&#8217;re short. The host portion is mostly zeroes. These are manually assigned. In this case they&#8217;re all web server addresses. I added them to demonstrate that the length of IPv6 addresses _is often up to you_.

Are there any patterns or address types I missed? Feel free to share them below.

 [1]: http://en.wikipedia.org/wiki/IPv6_address
 [2]: http://tools.ietf.org/html/rfc4291
 [3]: http://etherealmind.com/naming-ipv6-address-part-vote
 [4]: http://en.wikipedia.org/wiki/IPv6_address#General_allocation
 [5]: http://www.iana.org/assignments/ipv6-unicast-address-assignments/ipv6-unicast-address-assignments.xml
 [6]: http://en.wikipedia.org/wiki/ISATAP
 [7]: http://en.wikipedia.org/wiki/IPv6#Stateless_address_autoconfiguration_.28SLAAC.29

## Comments

### Comment by Erik on 2011-02-09 10:22:43 +0000
Great post Gerald!

Interesting that you too have noticed the need for a better name for the Chazwazza/Chunk/Hextet in IPv6: <a href="http://www.netresec.com/?page=Blog&#038;month=2011-02&#038;post=Name-the-Chazwazza-in-IPv6" rel="nofollow ugc">http://www.netresec.com/?page=Blog&month=2011-02&post=Name-the-Chazwazza-in-IPv6</a>

### Comment by Alex on 2011-02-17 23:44:42 +0000
The explanations are clear, thank you. Indeed, they&#8217;re not that hard to read, when you think about it.

### Comment by Cassondra on 2011-02-24 03:44:24 +0000
Just thought I&#8217;d let you know your FAQ page talks about the &#8220;man page&#8221; instead of the &#8220;main page&#8221;. While I&#8217;m sure a man page would be interesting, I&#8217;m also fairly sure it&#8217;s not what you meant. 😉  
Q 1.10: What protocols are currently supported?

A: There are currently hundreds of supported protocols and media. Details can be found in the wireshark(1) man page.

### Comment by Gerald Combs on 2011-02-24 08:40:10 +0000
@Cassondra In this case &#8220;man page&#8221; means just that. It&#8217;s an abbreviation for &#8220;manual page&#8221;: <a href="http://en.wikipedia.org/wiki/Man_page" rel="nofollow ugc">http://en.wikipedia.org/wiki/Man_page</a>

### Comment by Rob on 2011-03-01 13:04:03 +0000
Hi Gerald, 

This is completely unrelated to your post, but I wrote a script that helps automate the Wireshark install for OS X 10.6. The script only requires that you mount the dmg. It will then prompt you for the admin password and user short name to modify the permissions necessary for Wireshark to function. I&#8217;d love to send it to you if I could. 

Thanks.

### Comment by Gerald Combs on 2011-03-01 13:44:27 +0000
@Rob Can you send the script to the wireshark-dev mailing list or attach it to a bug at bugs.wireshark.org?

### Comment by Rob on 2011-03-01 21:02:18 +0000
Thanks Gerald. Just send the script to the dev mailing list.

### Comment by Oyvind on 2011-03-07 02:48:37 +0000
Facebook has a quite amusing IPv& address:  
<a href="http://www.v6.facebook.com" rel="nofollow ugc">http://www.v6.facebook.com</a>. 3600 IN AAAA 2620:0:1cfe:face:b00c::3

(Hint: face:b00c)