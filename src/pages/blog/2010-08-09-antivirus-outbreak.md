---
title: Antivirus Outbreak
author: Gerald Combs
type: post
date: 2010-08-09T18:00:49+00:00
url: /2010/08/antivirus-outbreak/
categories:
  - Analysis
  - Info

---
### Wednesday, August 4, 8:00 AM

We receive a phone call from someone complaining about &#8220;Wireshark Antivirus&#8221;. I take the call. The person on the other end isn&#8217;t able to provide many details other than that a program named &#8220;Wireshark Antivirus&#8221; is displaying some a shield and directing him to the cacetech.com web site.

This is new. We&#8217;ve been on the receiving end of a few [false positives][1] in the past but this is new. Some jackass is using our name do do harm.

This will not end well.<!--more-->

### August 4, Morning

I start searching using Google and Bing, looking for other reports or any details. This is my job for the rest of the day.

So far our only exposure is through reports from other people. A forum post mentions &#8220;Wireshark Antivirus.exe&#8221;. I ask for screen shots so I can at least put an image online but don&#8217;t received any.

The calls continue, but are mercifully few. I add news items to [www.wireshark.org][2] and [www.cacetech.com][3] and send an email to [wireshark-users and wireshark-dev][4].

This will not end well.

### August 4, Afternoon

Two discussions pop up on Yahoo! Answers. This is a reputation-based Q&A site. Someone posts erroneous information but I can&#8217;t correct it. How do you get enough reputation to be helpful in an emergency?

At around 2:00 PM posts start showing up with recommendations for cleaning up the trojan.

### Thursday, August 5

We get our first angry letter! Threats and foul language and everything!

More calls come in. Most AV software has been updated to catch the code if it hadn&#8217;t already done so.

This will not end well.

### Friday, August 6

The reports and calls taper off.

By this time several blog entries and news articles have covered the malware. I add them to the news items on the Wireshark and CACE web sites.

This will not end well.

### Saturday, August 7

More cussing and threats via email. Someone managed to find our contact information on the CACE web site, but completely missed the _&#8220;Wireshark Antivirus&#8221; Malware_ news banner at the top of the home page.

This will not end well.

### Monday, August 9

The crap-storm continues. We&#8217;re trying to help as best we can.

### Tuesday, August 10

Yahoo! Answers deleted one of my comments because it was flagged as spam. Thanks Yahoo! You guys are swell!

## Lessons:

**Communicate**. Luckily its victims were visiting www.cacetech.com, so we could pass along updates in near real time. Google and Bing helped track down users posting questions to online forums. I responded to each question with any information I had at the time.

**People don&#8217;t run AV software**. Seriously — you should at least be running something like MS Security Essentials by now.

**Even cake is dangerous**. One of the infections apparently happened while looking for pictures of cake on Flickr.

 [1]: http://wiki.wireshark.org/FalsePositives "False positive list"
 [2]: http://www.wireshark.org/news/20100804.html
 [3]: http://www.cacetech.com/news/2010/08/wireshark-antivirus-malware/
 [4]: http://www.wireshark.org/lists/wireshark-users/201008/msg00017.html

## Comments

### Comment by James Wylie on 2010-08-09 13:58:08 +0000
Gents,

I&#8217;ve had two customers in the past few weeks with virus infections from an app called Wireshark Antivirus. This was strange becuase I used your app a few years back. Took me a minute to realize that it was you guys and that some bonehead was using your name to exploit with bad character your company. 

How can I help &#8211; 

Mr Wylie

### Comment by Gerald Combs on 2010-08-09 18:11:19 +0000
@James It sounds like you&#8217;re helping already.

### Comment by mary chang on 2010-08-09 20:35:21 +0000
hello,  
something calling itself WIRESHARK ANTIVIRUS installed itself on my computer & seems to insist on a subscription of some sort. I wonder if your program can uninstall it? I have notified CONSUMER FRAUD REPORTING.ORG. Many thanks for any help!  
MARY CHANG.

### Comment by Lee Anne Farnham on 2010-08-09 21:19:22 +0000
How do I get rid of this sharkware virus? It tagged on to my computer this morning when I was taking a look at wedding anouncement web sites.

I will also send an email to consumer fraud reporting.org.

### Comment by Gerald Combs on 2010-08-09 21:31:07 +0000
Mary & Lee Anne,

There are a links with removal instructions at <a href="http://www.wireshark.org/news/20100804.html" rel="nofollow ugc">http://www.wireshark.org/news/20100804.html</a> . Googling for &#8220;wireshark antivirus&#8221; (WITH quotes) turns up a lot more information about removing the trojan. I don&#8217;t have any way of testing them here and so can&#8217;t recommend any particular one.

### Comment by belensaurus on 2010-08-12 22:48:11 +0000
i got the wireshark thingy and i managed to get rid of it,  
download thee Malwarebytes&#8217; Anti-Malware program and it will actually get rid of it  
the wireshark program thingy wont let the program pop out but all you have to do it press the alt+ctrl+delete keys together and youll get the windows task manager pc lick on the wireshark and end the task then once the malwarebites program pops out do a quick scan and once the scan is finished remove the threats and your done your computer will restart and your computer will be ok go on malwarebites again and delete the threats and your done

### Comment by Matt on 2010-08-13 10:50:08 +0000
The MalwareBytes solution seems to have eliminated the bug itself. However, further investigation has revealed that my browser is hijacked. I do not know if this was part of the Wireshark Antivirus bug or some prior threat I missed, but Googling &#8220;Malwarebytes&#8221; and following any of the links redirects me to off-the-wall websites that I&#8217;m sure are attempting to add more malicious garbage to my machine. I highly promote MalwareBytes, but be very careful attempting to download it. You may want to DL it from the comfort of another (uninfected) machine, and copy the installer to your infected machine. Also, you may need other solutions besides MBAM if your browser has been hijacked as mine has.

### Comment by margy on 2010-08-13 11:37:00 +0000
how to do you know if your browser&#8217;s been hijacked? I have this Wireshark AV thing and can&#8217;t open apps to download anything to get rid of it. Had just downloaded MalwareBytes the night before&#8230;then got this. Can&#8217;t open MB to even scan

### Comment by Gerald Combs on 2010-08-13 12:15:07 +0000
@margy According to a Malwarebytes forum post you can rename mbam.exe to something else:

<a href="http://forums.malwarebytes.org/index.php?s=bf5375540445801cd46624397aa2918a&#038;showtopic=59850&#038;pid=297318&#038;st=0&#038;#entry297318" rel="nofollow ugc">http://forums.malwarebytes.org/index.php?s=bf5375540445801cd46624397aa2918a&showtopic=59850&pid=297318&st=0&#entry297318</a>

### Comment by brian on 2010-08-13 17:36:36 +0000
For those of you having issues running malwarebytes or other removal tool, your best bet is to boot in Safe Mode prior to executing anything. To enter safe mode, simply pres F8 while your computer is in BIOS prior to windows start up.

### Comment by mary chang on 2010-08-13 19:15:13 +0000
Success to report! Our computer guru has solved all my problems, cleaned the whole system, besides identifying & removing that fake program. I intend to forward the fake&#8217;s name to Fraud Prevention authorities. If anybody wants to know, I can share my guru&#8217;s name &#8212; he has a huge reputation in our counties.

### Comment by Curt on 2010-08-19 23:24:47 +0000
Is there a chance to monitor ports on unmanaged switches and the NIC´s of the machines attached to these ports?  
I am experiencing ports to be hung up by machines in a way that they are not reachable anymore. The switch seems to be physically well but traffic to these ports is impossible.

### Comment by James Eighmey on 2010-08-21 10:16:47 +0000
If you are a newbie to system security. You can run clamav portable or stinger to remove wireshark anti-virus. here are the links to both. McAfee Stinger &#8211; <a href="http://vil.nai.com/vil/stinger/" rel="nofollow ugc">http://vil.nai.com/vil/stinger/</a> ClamAV Portable &#8211; <a href="http://portableapps.com/apps/utilities/clamwin_portable" rel="nofollow ugc">http://portableapps.com/apps/utilities/clamwin_portable</a> Your best bet is to run these from a flashdrive or memory card, and download them from a clean system.

### Comment by Jamie on 2010-08-23 16:20:38 +0000
Wow&#8230; There&#8217;s some really stupid people floating around. &#8220;Wireshark&#8221; is an awesome packet-sniffing program. &#8220;Wireshark Antivirus&#8221; is a virus, and is not related to Wireshark in any way. Get a brain, people.

I would smack you people so hard, if I could. Give Gerald a break from your stupidity&#8230;

### Comment by Joe Sammarco on 2010-08-24 13:13:10 +0000
This piece of malware is almost indistinguishable from the &#8220;SuperAntivirus 09&#8221; bug of recent fame. These idiots probably pulled the name &#8220;Wireshark&#8221; out of the blue because it sounded cool to them. The bug is easily eradicated by running the free application &#8220;Malwarebytes anti malware scanner&#8221; in windows safe mode. Just download the free software and make sure it updates before you scan with it. If you are not computer literate enough to do this for yourself, there are plenty of guys like me around willing to charge for this work.

### Comment by Chris Maynard on 2010-08-29 07:36:45 +0000
Wow, how sad is it that the first site listed after a google or yahoo! search for wireshark is &#8220;Wireshark Removal&#8221;.

### Comment by Michael McNamara on 2010-08-30 20:37:38 +0000
I&#8217;ve been on the receiving end of a few similar situations. Unfortunately you&#8217;ve got to bite your tongue and soldier along. You did a great job of communicating the issue once you learned of it. It&#8217;s a shame that users continue to be the mindless people that we know them to be.

Cheers!

### Comment by Jason Cruse on 2010-08-31 07:58:50 +0000
Well I do computer work and let me tell you this and other fakeAlert programs and rogue spyware is crazy here in ohio. some let it go as far as were the system is so far bogged down that I end up having to do a renistall. Usually you can get rid of everthing but the redirector. Its my job&#8230;but still a pain.

### Comment by M. O'Connor on 2010-09-16 13:16:58 +0000
Don&#8217;t want to sound flippant but&#8230;

Whoever created the wireshark AV app has created a new definition of &#8220;Wireshark&#8221; 🙂