---
title: Used Cars and Stub Installers
author: Gerald Combs
type: post
date: 2011-12-06T19:59:28+00:00
url: /2011/12/gratuitous-used-car-analogy/
categories:
  - Announcement
  - Infrastructure
  - Security

---
The Wireshark development team works hard to earn the respect of our users. This includes making sure that downloading and installing Wireshark is as easy and trouble-free as possible. Right now the vast majority of our users can go to [www.wireshark.org][1], follow the big green arrows, and immediately download the appropriate Wireshark package for their platform.

For many years a number of third party sites have also offered Wireshark downloads. Typing &#8220;wireshark download&#8221; into your favorite search engine will turn up a bunch of them, usually just below links to wireshark.org. These sites are popular and often provide valuable services such as reviews and malware prescreening. They also reside outside the Wireshark ecosystem — we don&#8217;t link to them and aren&#8217;t affiliated with any of them.

<div id="attachment_511" style="width: 190px" class="wp-caption alignright">
  <a href="https://blog.wireshark.org/wp-content/uploads/2011/12/used-car-salesman-180.jpg"><img loading="lazy" decoding="async" aria-describedby="caption-attachment-511" class="size-full wp-image-511" title="used-car-salesman-180" src="https://blog.wireshark.org/wp-content/uploads/2011/12/used-car-salesman-180.jpg" alt="" width="180" height="242" /></a>
  
  <p id="caption-attachment-511" class="wp-caption-text">
    "This is the Cadillac of invasive toolbars at a Chevy price!"
  </p>
</div>

Sometimes these sites abuse their relationship with their users. For example a few months ago Download.com [started using a stub installer which tries to get you to install various toolbars][2] and who-knows-what-else before it installs the package you ultimately want, much like a sleazy car salesman trying to bundle add-ons you don&#8217;t want or need.

This sort of bottom-feeding behavior is harmful to our user community and exploits the goodwill we have with our users. [Brian Krebs][3] and [Gordon &#8220;Fyodor&#8221; Lyon][4] describe the problem with much more depth and eloquence than I can.

I sent a request to Download.com to disable their stub installer for Wireshark. They complied, but there are dozens of other download sites. Trying to keep tabs on all of them would result in a never-ending game of Whac-A-Mole®.

On behalf of the Wireshark development team I promise to provide easily accessible, direct downloads of Wireshark from wireshark.org just as we always have. If you choose to download Wireshark somewhere else we can&#8217;t guarantee that the experience will be free of shenanigans so please be careful.

 [1]: http://www.wireshark.org/ "Wireshark"
 [2]: http://www.extremetech.com/computing/93504-download-com-wraps-downloads-in-bloatware-lies-about-motivations
 [3]: http://krebsonsecurity.com/2011/12/download-com-bundling-toolbars-trojans/
 [4]: http://seclists.org/nmap-hackers/2011/5

## Comments

### Comment by Sean B on 2011-12-07 01:36:37 +0000
But they just wanted to &#8216;wrap&#8217; all these nice programs in an extra little blanket for&#8230;warmth, and safe-keeping&#8230;and stuff. I mean who notices extra toolbars and new default search engines? Intrusive? Infuriating? Nonsense.