---
title: Filtering DSCP
author: Gerald Combs
type: post
date: 2009-09-21T22:34:34+00:00
excerpt: DSCP is used to divide network traffic into classes, e.g. to give special treatment to VoIP. This shows you how to create a DSCP capture filter.
url: /2009/09/filtering-dscp/
categories:
  - Protocols
  - Tip
tags:
  - bpf
  - capture filter
  - diffserv
  - ip

---
The second byte in the IPv4 header (aka &#8220;those bits you&#8217;ve probably never, ever looked at&#8221;) is used for Differentiated Services, or DiffServ. It&#8217;s split into two parts: the 6 most significant bits define the [DSCP (differentiated services code point)][1] and the two least significant bits are for [ECN (explicit congestion notification)][2]. You can use DSCP to divide your traffic into different classes. For example, Asterisk might use the following DiffServ value, which corresponds [EF (Expedited Forwarding)][3]:

<pre style="padding-left: 30px;"><span style="color: #008000;">DSCP</span>  <span style="color: #0000ff;">ECN
</span><span style="color: #008000;">101110</span><span style="color: #0000ff;">00</span></pre>

If your networking equipment is sufficiently aware, this traffic will receive preferential treatment.

You can filter these values pretty easily using the [ip.dsfield.dscp][4] display filter — just right-click on the DSCP field in the packet like so:

<div id="attachment_109" style="width: 493px" class="wp-caption alignnone">
  <img loading="lazy" decoding="async" aria-describedby="caption-attachment-109" class="size-full wp-image-109" title="dscp-filter" alt="Applying a DSCP display filter" src="https://blog.wireshark.org/wp-content/uploads/2009/09/dscp-filter1.png" width="483" height="158" />
  
  <p id="caption-attachment-109" class="wp-caption-text">
    Applying a DSCP display filter
  </p>
</div>

What if you need to use DSCP in a capture filter?<!--more-->

To match against a particular DSCP codepoint using BPF (WinPcap/libpcap&#8217;s filtering language) you need to take the bit pattern, left-shift it two places to account for the ECN, and mask out the ECN. For EF (101110) you&#8217;d have do something like this:

  1. Take 101110 and shift it left two bits: 10111000
  2. Convert it to hex: 0xb8
  3. Create a filter, masking out the ECN bits:

<pre style="padding-left: 30px;">ip[1] & 0xfc == 0xb8</pre>

Cisco has a list of code points at [http://www.cisco.com/en/US/tech/tk543/tk757/technologies\_tech\_note09186a00800949f2.shtml][5]

P.S. To make matters more confusing, the DiffServ field was originally called &#8220;Type of Service.&#8221;

 [1]: http://tools.ietf.org/html/rfc2474
 [2]: http://tools.ietf.org/html/rfc3168
 [3]: http://tools.ietf.org/html/rfc2598
 [4]: http://www.wireshark.org/docs/dfref/i/ip.html
 [5]: http://www.cisco.com/en/US/tech/tk543/tk757/technologies_tech_note09186a00800949f2.shtml