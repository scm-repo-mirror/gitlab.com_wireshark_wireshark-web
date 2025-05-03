---
title: The Cloudflare Incident And Its Impact On Wireshark.org
author: Gerald Combs
type: post
date: 2017-02-25T18:39:29+00:00
url: /2017/02/the-cloudflare-incident-and-its-impact-on-wireshark-org/
categories:
  - Announcement
  - Security

---
Cloudflare recently announced a security incident that potentially impacts anyone who visited various wireshark.org and winpcap.org sites for the past six months.

### What happened?

Cloudflare is a popular service that provides content delivery, DDoS protection and DNS services for web sites.

A software bug Cloudflare&#8217;s servers leaked potentially sensitive information. Some of that information ended up in caches all over the Internet. At Google, Microsoft, your ISP, your company&#8217;s or university&#8217;s proxy servers, and elsewhere. Due to the randomness and distributed nature of the bug, it&#8217;s difficult to know what the full impact is. [Cloudflare provides the following estimate][1]:

&#8220;The greatest period of impact was from February 13 and February 18 with around 1 in every 3,300,000 HTTP requests through Cloudflare potentially resulting in memory leakage (thatâ€™s about 0.00003% of requests).&#8221;

The bug was introduced on September 22, 2016 and fixed on February 18th, 2017.

The Google Project Zero bug describing the issue in detail can be found at <https://bugs.chromium.org/p/project-zero/issues/detail?id=1139>

Cloudflare&#8217;s incident report can be found at <https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/>

The initial Hacker News discussion can be found at <https://news.ycombinator.com/item?id=13718752>

### Was Wireshark affected?

The following wireshark.org and winpcap.org sites were behind Cloudflare proxies during the period in question:

  * ask.wirehsark.org
  * blog.wireshark.org
  * bugs.wireshark.org
  * sharkfest.wireshark.org
  * sharkfesteurope.wireshark.org
  * wiki.wireshark.org
  * www.wireshark.org
  * www.winpcap.org

Wireshark&#8217;s download servers (*.dl.wireshark.org), buildbot.wireshark.org and code.wireshark.org were not behind Cloudflare.

### I browsed to a one of the sites listed above between September 22nd, 2016 and February 18th, 2017. Am I affected?

The chances are slim, but those chances are not zero.

Most of the content that we serve is &#8220;static&#8221; and &#8220;public.&#8221; That is, it&#8217;s the same for everyone and doesn&#8217;t contain any sensitive information. The risk exposed by Cloudflare is from dynamic content that contains sensitive information such as the login page on ask, bugs, wiki, etc. Our web sites get frequent requests for static content, but dynamic requests are relatively infrequent.

In a world where everyone has infinite free time I would have no qualms about recommending that everyone with a wireshark.org account change his or her passwords. However, this is the real world and your time is valuable. If you logged in to one of our sites and used a unique password it might not be worth your time to change it. On the other hand, if your professional reputation depends on your ask.wireshark.org score you probably should. If you have any sort of administrative access you definitely should. Most of our users fall into the first category.

If you&#8217;re wondering why it looks like I&#8217;m downplaying the importance of changing your wireshark.org passwords, see the next question.

### I used a web browser, smart phone, or an internet-connected wearable doohickey between September 22nd, 2016 and February 18th, 2017. Am I affected?

I honestly don&#8217;t know. The chances are almost certainly not zero.

Cloudflare is a very popular service. At the time of this writing an [unofficial list of affected sites][2] stands at more than four million entries and counting. It includes many of the world&#8217;s most popular web sites.

If you&#8217;re going to spend time changing passwords, doing so for sites that deal with finance, email, DNA testing, dating, and other parts of your personal life probably ranks higher than that for, say, the Wireshark wiki.

### Isn&#8217;t a vague answer like &#8220;the chances are slim but not zero&#8221; a frustratingly craptastic one compared to a definitive &#8220;yes&#8221; or &#8220;no&#8221;?

Yes, but it&#8217;s also the honest and correct one.

### Update: March 2, 2017

Yesterday Cloudflare posted an update on the issue at <https://blog.cloudflare.com/quantifying-the-impact-of-cloudbleed/>. In it they posted the following leak estimates:

     Requests per Month       Anticipated Leaks
     ------------------       -----------------
            200B â€“ 300B         22,356 â€“ 33,534
            100B â€“ 200B         11,427 â€“ 22,356
             50B â€“ 100B          5,962 â€“ 11,427
              10B â€“ 50B           1,118 â€“ 5,926
               1B â€“ 10B             112 â€“ 1,118
              500M â€“ 1B                56 â€“ 112
            250M â€“ 500M                 25 â€“ 56
            100M â€“ 250M                 11 â€“ 25
             50M â€“ 100M                  6 â€“ 11
              10M â€“ 50M                   1 â€“ 6
                  < 10M                     < 1

The affected wireshark.org web sites get just over 10M requests per month combined. Private traffic is substantially less than that.

 [1]: https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/
 [2]: https://github.com/pirate/sites-using-cloudflare/blob/master/README.md

## Comments

### Comment by Graham Bloice on 2017-02-27 04:12:48 +0000
And the implications if using a remote authentication service rather than a password held on a Wireshark service, e.g. OAuth?

### Comment by Greg Gill on 2017-03-04 13:10:47 +0000
Not a good news at all.  
&#8220;I browsed to a one of the sites listed above between September 22nd, 2016 and February 18th, 2017. Am I affected? The chances are slim, but those chances are not zero&#8221;

### Comment by Dustin DeTorres on 2017-03-23 04:48:57 +0000
Is there anything a user should do?