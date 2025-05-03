---
title: Polycom IP Phone Boot Analysis
author: Gerald Combs
type: post
date: 2009-09-28T21:20:29+00:00
url: /2009/09/polycom-ip-phone-boot-analysis/
categories:
  - Analysis
tags:
  - ftp
  - voip

---
We use Polycom SoundPoint IP phones here at the CACE Technologies World Domination Secret Lair. While troubleshooting a different problem recently I noticed that the phones do something funny. During the boot process they obtain an IP address via DHCP, similar to most PCs. A DHCP option tells the phones to fetch their configuration and firmware from an FTP server. The funny part is that some of the FTP transfers were failing even though the phones booted up just fine:

<div id="attachment_143" style="width: 468px" class="wp-caption alignnone">
  <img loading="lazy" decoding="async" aria-describedby="caption-attachment-143" class="size-full wp-image-143" title="SIP firmware failure" src="https://blog.wireshark.org/wp-content/uploads/2009/09/SIP-firmware-failure.png" alt="SIP firmware download failure" width="458" height="255" />
  
  <p id="caption-attachment-143" class="wp-caption-text">
    SIP firmware download failure
  </p>
</div>

At packet 175 the phone starts to download _sip.ld_, the SIP firmware image. The transfer starts at packet 177, but the phone cuts the transfer short at packet 181. The phone then behaves as if nothing is wrong. What&#8217;s going on here? <!--more-->

At this point the phone **might** have an up-to-date copy of the SIP firmware. It would be nice if it could avoid downloading this file every time it booted up. The file is 15 MB, so in some environments this would be **really** nice. (Imagine a thousand phones trying to download this file at the same time after a power outage. Over a fractional T1. That&#8217;s flapping.) Unfortunately methods for comparing files via FTP or HTTP to ones you already have are either [rarely used][1] or [not supported at all][2].

Running the _strings_ command on the firmware turns up the following tidbit at the beginning of the file:

<pre style="padding-left: 30px;">Checksum=0x00008c5e</pre>

It looks like the phones look for the checksum in the firmware header and drop the connection once they&#8217;ve determined they already have an up-to-date copy.

This is a very roundabout way of showing that sometimes error conditions on your network are not only normal but beneficial.

 [1]: http://www.ietf.org/rfc/rfc1864.txt
 [2]: http://cwiki.apache.org/FTPSERVER/draft-twine-ftpmd5-00.html

## Comments

### Comment by bperkic on 2009-09-30 01:07:36 +0000
Good point! Thx

### Comment by rogio on 2009-10-23 09:16:35 +0000
Great Read.

### Comment by Oldcommguy on 2009-11-05 11:01:59 +0000
It is no longer a secret&#8230;now we know where you are at!!!!

Great article &#8211; Flapping indeed and an real OMG!