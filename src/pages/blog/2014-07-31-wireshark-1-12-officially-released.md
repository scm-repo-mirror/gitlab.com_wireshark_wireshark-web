---
title: Wireshark 1.12 Officially Released!
author: Evan Huus
type: post
date: 2014-07-31T22:40:45+00:00
url: /2014/07/wireshark-1-12-officially-released/
categories:
  - Announcement
tags:
  - announcement
  - release

---
We are proud to announce the release of Wireshark 1.12.0! This is a fairly significant release for us, as we expect it to be the very last release using the GTK toolkit in the default interface (see <a title="We’re switching to Qt." href="https://blog.wireshark.org/2013/10/switching-to-qt/" target="_blank">this post</a> for our plans to replace it).

Wireshark 1.12 contains a substantial number of fixes and new features, representing just over a year of development effort. Check out <a title="Wireshark 1.12 Release Notes" href="https://www.wireshark.org/docs/relnotes/wireshark-1.12.0.html" target="_blank">the release notes</a> for full information on what&#8217;s new and improved, and <a title="Download WIreshark" href="https://www.wireshark.org/download.html" target="_blank">download it now</a>!

If you have any issues with the new version, please file a report in our [bug tracker][1].

 [1]: https://bugs.wireshark.org/bugzilla/ "Wireshark Bugzilla"

## Comments

### Comment by L.Grove on 2014-08-05 10:37:44 +0000
Version 1.12 does not capture IEC61850 MMS massage any more. The MMS will be shown in T.125. This is not right.

### Comment by Evan Huus on 2014-08-05 12:14:43 +0000
@L.Grove this is not the best place for bug reports: please file an issue in Bugzilla (<a href="https://bugs.wireshark.org/bugzilla/" rel="nofollow ugc">https://bugs.wireshark.org/bugzilla/</a>)

### Comment by L.Grove on 2014-08-07 08:49:35 +0000
@Evan Huus, thanks, I didn&#8217;t know there is bugzilla

### Comment by Andy Konecny on 2014-08-09 18:50:36 +0000
The install faults on one bit, that it uninstalls the previous version, and only then tells me there may be issues running it on XP and it recommends the version it just uninstalled. Kind of backwards.  
Yes some of us are still stuck with some XP around because software doesn&#8217;t self recompile its own architecture to work on Vista+, especially when the source code is no longer available. Think about that great tool you found on the internet who&#8217;s author passed away years ago.  
So far version 1.12 hasn&#8217;t blown up on XP.

### Comment by Graham Bloice on 2014-08-10 04:12:51 +0000
@ Andy Konency, from the release notes:

2.4. Platform Support

Support for Windows XP has been deprecated. We will make an effort to support it for as long as possible but our ability to do so depends on upstream packages and other factors beyond our control.

However the installer could warn XP users before doing anything.

### Comment by ladroop on 2014-08-11 08:42:45 +0000
i&#8217;m not a specialist in this but i used it to capture some packages from a rtmpt stream (filter rtmpt.function.response).  
version 1.10.7 captures them , version 1.12 does not

### Comment by Evan Huus on 2014-08-11 08:58:08 +0000
@ladroop this is not the best place for bug reports: please file an issue in Bugzilla (<a href="https://bugs.wireshark.org/bugzilla/" rel="nofollow ugc">https://bugs.wireshark.org/bugzilla/</a>)

### Comment by OSX Fangirl on 2014-08-14 10:48:21 +0000
So I see wireshark still requires X11. Double U, Tee, Eff m8?

### Comment by Evan Huus on 2014-08-14 11:09:58 +0000
@OSXFangirl this is the very last release requiring X11 &#8211; as mentioned in the post we are in the process of moving from GTK+ to Qt, which includes a native OSX UI among other goodies. I believe the x64 development builds (the &#8220;1.99&#8221; versions at <a href="https://www.wireshark.org/download/automated/osx/" rel="nofollow ugc">https://www.wireshark.org/download/automated/osx/</a>) already ship with a basic Qt UI, though it is by no means complete yet.

### Comment by Idan on 2014-08-23 09:22:41 +0000
Evan,  
Just wondering whether the new UI will support retina displays, right now it looks quite pixelated.

### Comment by Evan Huus on 2014-08-23 10:42:55 +0000
@Idan I don&#8217;t know; I imagine Qt does support retina for the things it provides, but we may need to do some work on our end to provide retina logos etc. Perhaps try asking on one of our mailing lists: <a href="https://www.wireshark.org/lists/" rel="nofollow ugc">https://www.wireshark.org/lists/</a>