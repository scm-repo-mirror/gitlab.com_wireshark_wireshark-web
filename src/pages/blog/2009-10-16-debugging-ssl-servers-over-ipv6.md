---
title: Debugging SSL Servers Over IPv6
author: Gerald Combs
type: post
date: 2009-10-16T21:00:50+00:00
url: /2009/10/debugging-ssl-servers-over-ipv6/
categories:
  - Protocols
  - Tip
tags:
  - ipv6
  - nmap
  - ssl

---
An old-school method of debugging TCP-based services is to use telnet:

<pre>$ <span style="color: #333333;">telnet www.wireshark.org 80</span>
Trying 67.228.110.120...
Connected to www.wireshark.org.
Escape character is '^]'.
<span style="color: #008000;">HEAD / HTTP/1.0
Host: www.wireshark.org</span>

<span style="color: #000080;">HTTP/1.1 200 OK
Date: Fri, 16 Oct 2009 19:31:47 GMT
Server: Apache
Accept-Ranges: bytes
Cache-Control: max-age=3600
Vary: Accept-Encoding
X-Slogan: Be good. You never know who's running Wireshark nearby.
Content-Length: 9628
Connection: close
Content-Type: text/html</span>

Connection closed by foreign host.</pre>

_It&#8217;s like giving your web server a big ol&#8217; hug._

Most telnet clients do something very clever here. If you connect to a port other than 23 (or whatever _getservbyname_ returns when you feed it &#8220;telnet&#8221;) they will disable telnet protocol negotiation and switch to line mode. This gives you a raw, line-based connection which is just the thing you need to interact with an HTTP, POP, IMAP, FTP, or NNTP server.

Adding SSL and IPv6 to the mix complicates things. I&#8217;m in the process of making Wireshark&#8217;s public-facing services available over IPv6. It would be helpful to be able to test connectivity to each service before adding its corresponding AAAA record. Standard telnet clients support 6, but not SSL. OpenSSL&#8217;s _s_client_ command speaks SSL, but not over IPv6 (not on my systems, at least):

<pre>$ <span style="color: #333333;">openssl s_client -connect '[2607:f0d0:2001:e:1::123]:443'</span>
<span style="color: #800000;">getservbyname failure for f0d0:2001:e:1::123]:443</span></pre>

<pre>$ <span style="color: #333333;">openssl s_client -connect ipv6.wireshark.org:443</span>
<span style="color: #800000;">gethostbyname failure
connect:errno=110</span></pre>

Luckily Fyodor released Nmap 5 a while back. Nmap 5 includes _ncat_, which lets you connect over SSL+IPv6. It is now my new favorite service-poking utility.

<pre>$ <span style="color: #333333;">ncat -6 --ssl -v 2607:f0d0:2001:e:1::123 443</span>
Ncat version 5.00 ( http://nmap.org/ncat )
SSL connection to 2607:f0d0:2001:e:1::123:443. bugs.wireshark.org
SHA-1 fingerprint: F6BA 2EE9 DEEF 74D3 B4B0 86D7 F5DB 6237 FF7F 896A
<span style="color: #800000;"><span style="color: #008000;">HEAD /bugzilla/ HTTP/1.0
Host: bugs.wireshark.org</span>
</span>
<span style="color: #000080;">HTTP/1.1 200 OK
Date: Fri, 16 Oct 2009 20:26:23 GMT
Server: Apache
Vary: Accept-Encoding
Connection: close
Content-Type: text/html; charset=UTF-8</span></pre>

On many Linux distributions you can also use _telnet-ssl_:

<pre>telnet-ssl -z ssl 2607:f0d0:2001:e:1::123 443</pre>

## Comments

### Comment by Martijn Pepping on 2009-10-19 08:40:32 +0000
Instead of the telnet-ssl command the openssl command can be used, which is more likely to be available on a system.

For example, the openssl command can be used as:  
$ openssl s_client -connect hostname:443

In which &#8216;443&#8217; represents the tcp-portnumber the SSL-service is listening on.

### Comment by Gerald Combs on 2009-10-19 08:42:49 +0000
Does &#8216;openssl s_client -connect&#8217; support IPv6 on your system? It doesn&#8217;t on any of mine. See the red error text in the post.

### Comment by SSL Star on 2009-11-04 08:23:42 +0000
Great advice. I dont know how many times I have to tell people the very same things. Glad I’m not the only one.