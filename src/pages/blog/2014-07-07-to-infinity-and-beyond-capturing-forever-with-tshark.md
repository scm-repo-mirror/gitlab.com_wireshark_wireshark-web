---
title: To Infinity and Beyond! Capturing Forever with Tshark
author: Evan Huus
type: post
date: 2014-07-08T00:57:25+00:00
url: /2014/07/to-infinity-and-beyond-capturing-forever-with-tshark/
categories:
  - Announcement
tags:
  - infinite capture
  - new feature
  - ring buffers

---
Over the last couple of years that I&#8217;ve been involved with Wireshark, one issue has reared its head a significant number of times in a surprisingly varied number of ways. These range from &#8220;Capturing with tshark uses more and more memory!&#8221; to &#8220;I set tshark to capture in the background, and it keeps crashing!&#8221; to &#8220;How do I set up tshark to capture forever?&#8221;

Historically we&#8217;ve had no good answer to these complaints &#8211; Wireshark and tshark both only do what is called _stateful_ dissection. This means that they store what they&#8217;ve seen in memory and use that information to provide additional details about future packets, for example by matching requests with responses. While this provides substantial benefits — reassembly of protocols over TCP being probably the most obvious — it means that as the amount of traffic increases, so does the amount of memory needed to store all of that state. It also means that there&#8217;s no way for tshark to run forever unless you&#8217;ve got infinite memory (what&#8217;s your secret!?) or no traffic at all.

All of that has just changed. Wireshark and tshark have long had a feature that lets you rotate your packet capture across multiple files, preventing any one file from getting too large; to do this, <a title="Tshark Manual Page" href="https://www.wireshark.org/docs/man-pages/tshark.html#b_capture_ring_buffer_option" target="_blank">check out the &#8220;-b&#8221; flag to tshark</a>. This was handy for systems limited in disk space, but did nothing for the ever-growing memory usage. A few days ago, however, I landed a change in tshark&#8217;s master branch that makes it discard its internal state every time the capture rotates to a new file. This has one huge benefit: you can now capture (theoretically) forever with tshark by using the &#8220;-b&#8221; flag!

Like any experimental change however, it does currently have a number of limitations:

  * State is lost when we switch to a new file, so if two fragments of the same message get split across that file boundary, they will _not_ be reassembled. This is effectively unavoidable &#8211; while we considered discarding only very old state, this turns out to be extremely difficult with our current architecture. However, the result is that the dissection you get when capturing with &#8220;-b&#8221; should actually be closer now to the dissection you get when opening the individual files after the fact.
  * Discarding state can be a surprisingly expensive operation, so captures using this feature in high-traffic environments may see their dissection fall behind when switching to a new file. If you see this, please <a title="Wireshark Bug Tracker" href="https://bugs.wireshark.org/bugzilla/" target="_blank">file a bug report</a> with as much detail as you can provide, and we will try to smooth out the rough edges.
  * Memory usage might still grow a very small amount due to previously-hidden memory leaks now being much more obvious. Again, if you see anything problematic, please <a title="Wireshark Bug Tracker" href="https://bugs.wireshark.org/bugzilla/" target="_blank">file a bug report</a>.
  * This feature is limited to tshark only, it is not available in the graphical Wireshark interface. The graphical interface has to permit scrolling backwards to look at previously dissected packets, so it can&#8217;t discard anything until the entire capture is closed. _(Edit: This isn&#8217;t strictly true &#8211; now that I&#8217;ve actually checked my assumptions, it should be possible to make the GUI behave the same way. It will take some additional work though.)_
  * This feature is limited to the master branch only, it will not be in the upcoming 1.12 release. Given the substantial nature of the change, it was decided that it needed a chance to cook before being released as a &#8220;stable&#8221; feature. It is, however, present in the <a title="Wireshark Automated Build Directory" href="https://www.wireshark.org/download/automated/" target="_blank">1.99 automated development builds</a> as of this morning.

Please test it out and let us know what you think. Happy capturing!

## Comments

### Comment by Scott on 2014-07-07 21:03:19 +0000
I can&#8217;t see the reasoning for continuous analysis. If there&#8217;s a problem, more often than not, in my experience, a multi-hour or multi-day trace will reveal the source of the problem. 

And more to the point, how the heck can pouring through that much information&#8211;a continuous capture&#8211; produce any improvement? There are incremental opportunities to be sure, but that much information is just not practical. I know. That&#8217;s how we were packaging the data just to appease some people asking for it. Not worth it.

### Comment by Jim Baxter - PacketIQ on 2014-07-08 06:23:04 +0000
Great article &#8211; Thanks, Evan. Do I correctly interpret your discussion to mean that the graphical Wireshark interface can&#8217;t discard state to free memory when using the Ring Buffer option? Wasn&#8217;t aware of that.

### Comment by Evan Huus on 2014-07-08 12:48:15 +0000
@Scott People keep asking for it, so there must be use cases somewhere.

@Jim My apologies &#8211; you correctly interpreted my post, but I hadn&#8217;t checked one of my assumptions, so it should be possible to make the GUI behave the same way. I&#8217;ll have to take a look at that.

### Comment by Anders Broman on 2014-07-10 03:25:36 +0000
@Scott  
>I can’t see the reasoning for continuous analysis. If there’s a problem, more often than not, in my >experience, a multi-hour or multi-day trace will reveal the source of the problem.

That&#8217;s exactly it. That might not be possible without Evans change as tshark might run out of memory quite quickly under heavy traffic. Chosing the ring buffer file size apropriatly you would get chunks of a managable size for a given time period.

### Comment by Paul Offord on 2014-07-13 00:03:37 +0000
Hi Evan,

Interesting article. 

We run a lot of continuous captures to catch intermittent problems. We have always used dumpcap directly to avoid the memory problem. What advantage would we get running tshark rather than dumpcap.

Cheers&#8230;Paul

### Comment by Evan Huus on 2014-07-13 05:51:12 +0000
@Paul

Instantaeous alerting. Dumcap doesn&#8217;t do dissection, so if you want to actually find out what&#8217;s going on in the traffic you capture that way, you have to pull it off the server and run tshark/wireshark on it separately (in other words, it&#8217;s useful diagnostically after the fact, but can&#8217;t be used to detect errors itself). With tshark running continuous dissection you get the packets dissected right away, so you can actually raise alerts on that information if something is wrong, without waiting for the application proper to complain.