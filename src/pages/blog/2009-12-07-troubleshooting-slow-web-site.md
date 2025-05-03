---
title: Troubleshooting A Slow Web Site
author: Gerald Combs
type: post
date: 2009-12-08T01:58:00+00:00
url: /2009/12/troubleshooting-slow-web-site/
categories:
  - Analysis
tags:
  - ipv6
  - troubleshooting

---
A couple of weeks ago we had a strange problem in the CACE Technologies World Domination Secret Lair. Loris was having trouble loading the Wireshark blog. It was working fine on my machine so I checked some of the other machines in the office. I found the same problem on one of the development machines. Loading the page in Firebug showed that the object requests were stalling out every 20 seconds or so:  
<img loading="lazy" decoding="async" class="alignnone size-full wp-image-314" title="firebug-slow-blog" src="https://blog.wireshark.org/wp-content/uploads/2009/12/firebug-slow-blog.PNG" alt="firebug-slow-blog" width="511" height="426" />  
I fired up Wireshark and captured the browser attempting to connect to the blog:  
<img loading="lazy" decoding="async" class="alignnone size-full wp-image-315" title="ipv6 failure" src="https://blog.wireshark.org/wp-content/uploads/2009/12/ipv6-failure.PNG" alt="ipv6 failure" width="550" height="460" />  
The problem was immediately obvious. The browser attempted to connect to the blog&#8217;s IPv6 address (2607:f0d0:2001:e:1::1), timed out, and connected to the blog&#8217;s IPv4 address (67.228.110.126).

As it turns out Loris and I ran some IPv6 tests a long time ago and we added unique local addresses to our machines (mine was fd00:cace::4) . Since each machine had an IPv6 address the TCP stack assumed that there was general IPv6 connectivity. However, [our ISP is steadfastly ignoring IPv6][1] so end-to-end connectivity wasn&#8217;t there. After timing out the connection fell back to IPv4 and proceeded normally.

This sort of thing will likely crop up more and more often as we transition to IPv6. If either IPv4 or IPv6 connectivity fails, your applications will still have connectivity so the failure may not be immediately obvious. In this case Firefox stalled out but still managed to connect. If it used a [connect-by-name socket API][2] the failure wouldn&#8217;t have been evident at all.

 [1]: http://www.att.com/global-search/search.jsp?q=ipv6&tab=Bus&App_ID=SBUS&x=0&y=0
 [2]: http://www.stuartcheshire.org/IETF72/

## Comments

### Comment by siyu on 2010-01-28 17:58:55 +0000
thanks a lot.