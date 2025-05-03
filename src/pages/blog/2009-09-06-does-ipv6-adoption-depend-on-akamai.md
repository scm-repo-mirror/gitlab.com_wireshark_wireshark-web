---
title: Does IPv6 Adoption Depend on Akamai?
author: Gerald Combs
type: post
date: 2009-09-07T04:11:11+00:00
url: /2009/09/does-ipv6-adoption-depend-on-akamai/
openid_comments:
  - 'a:1:{i:0;s:1:"7";}'
categories:
  - Infrastructure
  - Protocols
tags:
  - ipv6

---
The ongoing effort to switch the entire planet over to IPv6 has a [chicken-and-egg problem][1]: there is little incentive to deploy it if no one else is using it. This is expected to change as IPv4 addresses become more scarce, but for the time being uptake is dismal (in the U.S. at least).

One easy way to measure IPv6 adoption is to see how many of Alexa&#8217;s top sites have AAAA records. [Hurricane Electric][2] and [Lars Eggert][3] do a good job of this. Following in their footsteps my own version of this data is shown below:

<div id="attachment_40" style="width: 363px" class="wp-caption alignnone">
  <img loading="lazy" decoding="async" aria-describedby="caption-attachment-40" class="size-full wp-image-40" title="v6 chart" src="https://blog.wireshark.org/wp-content/uploads/2009/09/v6-chart.png" alt="IPv6 Adoption - Alexa top 1000" width="353" height="175" />
  
  <p id="caption-attachment-40" class="wp-caption-text">
    IPv6 Adoption - Alexa top 1000
  </p>
</div>

It shows IPv6 adoption in Alexa&#8217;s top 1000 sites along with the number of sites using [Akamai][4]. The number of IPv6 sites is pretty small but the number of &#8220;testing&#8221; sites is encouraging. See the notes below for a detailed explanation and breakdown.

Who is Akamai? They&#8217;re a giant [content and application][5] delivery provider. <!--more-->If you serve out a bajillion pages to users all over the world, Akamai can help you do it more effectively. They also don&#8217;t support IPv6. According to a response I received from them they have no plans to deploy it any time soon. As you can see, if 

_just one company_ added IPv6 support, it would have a huge impact on content availability.

Two Akamai users stick out: Apple and Microsoft. Apple&#8217;s Airport Extreme gives home users [IPv6 automatically][6], but those users can&#8217;t access apple.com over IPv6. The same is true of microsoft.com —Windows Vista and 7 have excellent IPv6 support but you can&#8217;t use it to connect to Microsoft. Even worse, Microsoft has a test address (www.ipv6.microsoft.com) which is broken in two ways: it doesn&#8217;t follow accepted naming conventsions and it&#8217;s currently down.

When Akamai starts delivering IPv6 content, it will be a pretty big milestone.

Notes:

  1. The graph was generated using Amazon&#8217;s &#8220;top 1 million sites&#8221; data from September 6, 2009.
  2. Categories were tabulated thusly: &#8220;IPv6 Deployed&#8221; sites (5) had AAAA records for either _domain.com_ or _www.domain.com_. &#8220;IPv6 Testing&#8221; sites (16) had AAAA records for _ipv6.domain.com_, _www.ipv6.domain.com_, or _www6.domain.com_. &#8220;Akamai&#8221; sites (108) had CNAMEs pointing to one of the many Akamai domains (akadns.net, edgekey.net, edgesuite.net, or d4p.net).
  3. The data was fudged in two places due to overlap. Microsoft.com was categorized as &#8220;Akamai&#8221; for reasons discussed above. Sify.com had both test and production AAAA records. They were counted as &#8220;IPv6 Deployed.&#8221;
  4. Alexa is more of a random number generator rather than an accurate measurement of top web sites. They get their data from people with the Alexa toolbar installed. These people tend to be overly-interested in things like web hosting and search engine optimization. For example, I really like [SoftLayer][7] but there&#8217;s no way in Hell they should be in the [top 500][8].

 [1]: http://www.icann.org/en/meetings/lisbon/transcript-tutorial-ipv6-25mar07.htm
 [2]: http://bgp.he.net/ipv6-progress-report.cgi
 [3]: https://fit.nokia.com/lars/meter/ipv6.html
 [4]: http://www.akamai.com/
 [5]: http://en.wikipedia.org/wiki/Akamai_Technologies
 [6]: http://docs.info.apple.com/article.html?path=Airport/5.0/en/ap2054.html
 [7]: http://www.softlayer.com/
 [8]: http://alexa.com/siteinfo/softlayer.com

## Comments

### Comment by Liberty Miller on 2009-09-17 00:34:23 +0000
Good article! (& better than NCC&#8217;s &#8221; IPv6 Act Now&#8221; effort .. 😉

And this is HILARIOUS (in that &#8216;it&#8217;s-funny-because-it&#8217;s-so-true&#8217; kind of way):

&#8220;Even worse, Microsoft has a test address which is broken in two ways&#8230;&#8221; (etc.)

Reminds me of how I couldn&#8217;t find Microsoft sites using Microsoft&#8217;s search engine&#8230;

### Comment by epi on 2009-10-26 23:02:14 +0000
Scaricity is profitable. As you know money was once backed by scarce gold but currently it is only backed by the greed of hoarders. The limited ipv4 address space could change that and be used for creating a new monetary standard, unfortunately ipv6 would be inflationary.