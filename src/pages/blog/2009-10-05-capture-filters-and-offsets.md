---
title: Capture Filters and Offsets
author: Gerald Combs
type: post
date: 2009-10-05T13:03:53+00:00
url: /2009/10/capture-filters-and-offsets/
categories:
  - Tip
tags:
  - bpf
  - capture
  - capture filter
  - command line

---
A couple of questions have come up on the [wireshark-users][1] mailing list recently about using capture filters for MPLS and VLANs. Each user was having the same problem yet these are different network technologies — what do they have to do with each other?

The answer is _offsets_.

Let&#8217;s take an up-close and personal look at the capture filter &#8220;ip src host 10.16.32.48&#8221;. We can do this by running _tcpdump -d_, which takes a filter, compiles it, and dumps out the result. The dump of our filter looks like this:

<pre><span style="color: #008000;">(000) ldh      [12]
(001) jeq      #0x800           jt 2    jf 5</span>
<span style="color: #0000ff;">(002) ld       [26]</span>
<span style="color: #0000ff;">(003) jeq      #0xa102030       jt 4    jf 5</span>
(004) ret      #96
(005) ret      #0</pre>

If this makes no sense don&#8217;t worry. You just need to know that the <span style="color: #008000;">first two lines look for the IP ethertype (0x800) starting at byte 12</span> and the <span style="color: #0000ff;">next two lines look for the IP address 10.16.32.48 (0xa102030) starting at byte 26</span>. This is the minimum amount of checking required for that capture filter if you&#8217;re running IP over Ethernet.

What happens if you&#8217;re using 802.1q? <!--more-->

[802.1q inserts an extra four bytes in front of the ethertype][2], so this filter won&#8217;t do what you want. The ethertype will be at offset 16 instead of 12, and the IP source address will be at offset 30 instead of 26. Libpcap and WinPcap don&#8217;t know you&#8217;re using .1q, and adding a check to the filter code would add a lot of unnecessary overhead. We have to add the word &#8220;vlan&#8221; to our filter to get the right offsets, e.g. &#8220;vlan and ip src host 10.16.32.48&#8221;:

<pre>(000) ldh      [12]
(001) jeq      #0x8100          jt 2    jf 7
(002) ldh      [16]
(003) jeq      #0x800           jt 4    jf 7
<span style="color: #0000ff;">(004) ld       [30]</span>
<span style="color: #0000ff;">(005) jeq      #0xa102030       jt 6    jf 7</span>
(006) ret      #96
(007) ret      #0</pre>

There&#8217;s a gotcha here, though. What if we change the &#8220;and&#8221; to an &#8220;or&#8221;?

<pre>(000) ldh      [12]
(001) jeq      #0x8100          jt 6    jf 2
(002) ldh      [16]
(003) jeq      #0x800           jt 4    jf 7
<span style="color: #0000ff;">(004) ld       [30]</span>
<span style="color: #0000ff;">(005) jeq      #0xa102030       jt 6    jf 7</span>
(006) ret      #96
(007) ret      #0</pre>

We&#8217;re looking for the IP address at byte 30. Shouldn&#8217;t we be looking at both 26 and 30?

The filter compiler uses a base offset for fetching data from the packet. Any time you use &#8220;vlan&#8221;, &#8220;mpls&#8221;, or &#8220;pppoes&#8221; in a capture filter, this offset is increased **from that point on**. It&#8217;s also **cumulative**. That is, while all of these filters are logically equivalent, they&#8217;re not in practice:

<p style="padding-left: 30px;">
  ip src host 10.16.32.48 or vlan or vlan <span style="color: #808080;"><em>(Looks for 10.16.32.48 at offset 26)</em></span>
</p>

<p style="padding-left: 30px;">
  vlan or ip src host 10.16.32.48 or vlan <span style="color: #808080;"><em>(Now it&#8217;s looking at offset 30)</em></span>
</p>

<p style="padding-left: 30px;">
  vlan or vlan or ip src host 10.16.32.48 <span style="color: #808080;"><em>(Offset 34. When will it ever end?)</em></span>
</p>

&#8220;vlan&#8221; and &#8220;mpls&#8221; increase the base offset by 4. &#8220;pppoes&#8221; increases it by 8.

 [1]: http://www.wireshark.org/lists/
 [2]: http://en.wikipedia.org/wiki/802.1q