---
title: Wireshark and Pcap-ng
author: Gerald Combs
type: post
date: 2012-03-06T18:47:56+00:00
url: /2012/03/wireshark-and-pcap-ng/
openid_comments:
  - 'a:1:{i:0;s:3:"267";}'
categories:
  - Announcement
  - Info

---
When Wireshark 1.8.0 is released in the next few months it will introduce two major features: the ability to capture from multiple interfaces at once and the ability to annotate packets. These features have been on the wishlist for years and they will make Wireshark much more useful. They both share dependency on pcap-ng.

<div id="attachment_532" style="width: 463px" class="wp-caption alignright">
  <a href="https://blog.wireshark.org/wp-content/uploads/2012/03/packet-comment.png"><img loading="lazy" decoding="async" aria-describedby="caption-attachment-532" class="size-full wp-image-532" title="packet-comment" src="https://blog.wireshark.org/wp-content/uploads/2012/03/packet-comment.png" alt="Packet comment example" width="453" height="164" /></a>
  
  <p id="caption-attachment-532" class="wp-caption-text">
    Packet comment example
  </p>
</div>

[Pcap-ng][1] is Wireshark&#8217;s new default file format. It is more complex than its predecessor ([pcap][2]) but it&#8217;s also more flexible. Along with multiple interface types and annotations you can store host information, extended interface information, and much more. Wireshark has had basic support for pcap-ng for several years now and 1.8.0 will bring it to the forefront.

But there&#8217;s a catch. Suppose you sit down at a computer with Wireshark 1.7 or 1.8 installed. What file format will Wireshark use by default? Unfortunately the answer is &#8220;It depends.&#8221; If this is a fresh install of Wireshark on a new computer you&#8217;ll get pcap-ng files. If this is an upgrade from 1.6 or below you&#8217;ll get pcap files. If the preferences were changed or copied from another machine the default format will be affected as well.

There&#8217;s another catch. Suppose you&#8217;ve just saved a capture file and you want to read it using tcpdump, Cascade Pilot, Snort, or any of the dozens of other applications that use the classic pcap file format. What will happen? Again, it depends. If that application has been updated to support pcap-ng or if it&#8217;s using a recent version of libpcap it will probably work. Otherwise don&#8217;t hold your breath.

If you&#8217;re a Wireshark user you might want to try a [recent build][3] of Wireshark 1.7 to see the new features and new file format in action. If you&#8217;re a developer and your application reads pcap files you&#8217;re most likely in for some grief. For that I apologize. You should probably investigate adding pcap-ng support now before your users start complaining.

Despite the migration pains the switch to pcap-ng is long overdue and will make Wireshark more useful to more people.

 [1]: http://wiki.wireshark.org/Development/PcapNg "Pcap-Ng"
 [2]: http://wiki.wireshark.org/Development/LibpcapFileFormat "Pcap"
 [3]: http://www.wireshark.org/download/automated/

## Comments

### Comment by Guy Harris on 2012-03-06 11:05:49 +0000
In &#8220;If that application has been updated to support pcap-ng or if it’s using a recent version of libpcap it will probably work.&#8221;, &#8220;a recent version of libpcap&#8221; means &#8220;libpcap 1.1.0 or later&#8221;. Libpcap 1.1.0 and later versions (the current version is 1.2.1) can read pcap-NG files that have packets only from one interface (the &#8220;any&#8221; device counts as one interface in this context) or packets from multiple interfaces if all interfaces have the same link-layer header type and snapshot length.

For applications such as tcpdump that use libpcap to read capture files, using libpcap 1.1.0 or later is sufficient &#8211; no changes to the application itself are needed. The application won&#8217;t see the additional information Gerald refers to, but it will see the packets.

Applications that have their own code to read pcap files aren&#8217;t so lucky. (That&#8217;s why, when people asked what pcap files look like, I always warned them not to write their own code to read them, but to use libpcap instead. Wrappers for libpcap exist for languages such as Perl, Python, etc.)

Unfortunately, there&#8217;s currently no version of WinPcap based on libpcap 1.1.0 or later, so even WinPcap-based applications are out of luck on Windows.

### Comment by Mario Vilas on 2012-03-12 02:58:05 +0000
Will it be possible to migrate files from one format to the other? I understand some information may be lost in the process, even if it&#8217;s possible to extract packets coming from different interfaces into different .pcap output files.

### Comment by Gerald Combs on 2012-03-12 11:19:58 +0000
@Mario You can translate trace files with only one encapsulation type between a variety for formats (not just pcap and pcap-ng) using Wireshark, TShark, editcap, and mergecap. It&#8217;s a bit more complicated when multiple encapsulation types are involved. For example the current development version of mergecap returns an error when I try to merge files containing Ethernet, PPP, and IEEE 802.11 packets when it should arguably Just Work. Hopefully we&#8217;ll have that fixed for 1.8.0.

### Comment by Laura on 2012-03-13 15:16:05 +0000
HOORAH!

I can&#8217;t wait to see how people like the annotations! I&#8217;m going through hundreds of trace files adding notes regarding what&#8217;s good/bad in those files. This is a FABULOUS feature that I&#8217;ve been not-so-patiently waiting for! Congrats Gerald and all the faboo developers!

### Comment by Manjari Shukla on 2012-04-03 22:51:51 +0000
I need just that. thanks. Keep the good job up.