---
title: Wireshark.org and IPv6 plumbing
author: Gerald Combs
type: post
date: 2009-08-03T21:38:10+00:00
url: /2009/08/wireshark-or-ipv6-plumbing/
categories:
  - Infrastructure
tags:
  - ipv6

---
Wireshark has [supported IPv6][1] since dirt was new. Unfortunately, the wireshark.org web site has only been available over IPv4. **Until now**, that is. If you are IPv6-enabled, you can reach the Wireshark web site at <http://ipv6.wireshark.org>. Nota bene:

  * The address above is **only available** over IPv6.
  * The main address for the site (<http://www.wireshark.org>) is still IPv4-only. We&#8217;ll add an AAAA record after a suitable evaluation period.
  * Other Wireshark sites (such as the [bug tracker][2], [wiki][3], and [buildbot][4]) are still IPv4-only for the time being.

In order to encourage the adoption of IPv6 I think the phrases &#8220;indoor plumbing&#8221; and &#8220;outdoor plumbing&#8221; should be used to refer to native and tunneled IPv6, respectively. Once you point out that an ISP has outdoor plumbing, they&#8217;ll want to add native IPv6 support out of shame.

Examples:

  1. Wireshark.org is hosted at [SoftLayer][5]. They have indoor IPv6 plumbing.
  2. [Wave Broadband][6] is so behind the times! I&#8217;m stuck with outdoor IPv6 plumbing at home!

 [1]: http://wiki.wireshark.org/IPv6 "Wireshark IPv6"
 [2]: http://bugs.wireshark.org/
 [3]: http://wiki.wireshark.org/
 [4]: http://buildbot.wireshark.org/
 [5]: http://www.softlayer.com/
 [6]: http://wavebroadband.com/