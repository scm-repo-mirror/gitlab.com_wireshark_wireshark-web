---
title: Running Wireshark as You
author: Gerald Combs
type: post
date: 2010-02-04T20:11:57+00:00
url: /2010/02/running-wireshark-as-you/
categories:
  - Security
  - Tip
tags:
  - capture
  - Security

---
Running Wireshark on Linux involves an interesting challenge<sup>1</sup>: Capturing packets requires root access, but Wireshark is [big program][1] and we strongly recommend against running it with elevated privileges. On Linux it&#8217;s common to see Wireshark running as root, but this is nearly unheard for similarly-sized applications like Firefox and GIMP. How can we avoid running Wireshark as root?<!--more-->

UPDATE 2010-02-10: Made changes suggested by Jaap and Balint.

### A good way

Notice how I said &#8220;capturing packets requires root&#8221; above? Here&#8217;s a secret — Wireshark doesn&#8217;t capture packets. A separate program called [dumpcap][2] does. Compared to Wireshark, dumpcap is tiny. It&#8217;s much less complex and much safer to run as root. We can make it so that dumpcap runs as root and that only users in a particular group can run it:

<pre>$ sudo -s
# groupadd -g wireshark
# usermod -a -G wireshark gerald
# chgrp wireshark /usr/bin/dumpcap
# chmod 4750 /usr/bin/dumpcap
</pre>

### A better way

It&#8217;s also possible to let dumpcap do its job without involving root access at all. For a very long time Linux has allowed the use of fine-grained permissions called [capabilities][3]. In many recent distributions you can use the [setcap][4] utility to add capabilities to individual files.

Dumpcap needs CAP\_NET\_RAW and CAP\_NET\_ADMIN, so what do we need to feed setcap? On my Ubuntu Karmic system the setcap man page points you to [cap\_from\_text][5]. Cap\_from\_text points you to \_cap\_names, an array in the kernel. It would be nice if the setcap man page included a list of capability names along with a few examples. As it turns out, the names need to be in lower-case.

<pre>$ sudo -s
# sudo apt-get install libcap2-bin
# groupadd -g wireshark
# usermod -a -G wireshark gerald
# chmod 750 /usr/bin/dumpcap
# setcap cap_net_raw,cap_net_admin=eip /usr/bin/dumpcap
</pre>

<span style="color: #000000;">You can also set these capabilities for Wireshark and TShark directly. Fully-functional filesystem capabilities </span>is something the Linux world has needed for a very long time. I&#8217;m glad they&#8217;re finally seeing wide deployment.

### Who&#8217;s Doing This?

Debian and Gentoo are using group-based permissions for Wireshark. Ubuntu is [working on it][6]. Hopefully the other distributions will follow suit.

<span style="color: #808080;"><br /> 1. This is a problem on other systems too, but it&#8217;s usually easier to solve. On Windows you can run the NPF service at startup. On OS X you can use ChmodBPF.<br /> </span>

 [1]: http://www.wireshark.org/download/automated/sloccount.txt
 [2]: http://www.wireshark.org/docs/man-pages/dumpcap.html
 [3]: http://manpages.ubuntu.com/manpages/intrepid/man7/capabilities.7.html
 [4]: http://manpages.ubuntu.com/manpages/intrepid/man8/setcap.8.html
 [5]: http://manpages.ubuntu.com/manpages/intrepid/man3/cap_from_text.3.html
 [6]: http://brainstorm.ubuntu.com/idea/14140/

## Comments

### Comment by Jake on 2010-02-08 05:45:00 +0000
Note that the recent Debian packages already implement this, something you&#8217;ll notice when installing them. Thanks Balint. For Ubuntu it&#8217;s still on Wishlist status.

### Comment by Balint on 2010-02-10 04:11:39 +0000
Gerald,  
Could you please suggest using the wireshark system group instead of packetcapture?  
Gentoo and Debian already use wireshark group, and it would be easier for newcomers to use the same group name everywhere.

I plan to update the Debian packages to use setcap, thanks for the hint.

### Comment by Gerald Combs on 2010-02-10 10:59:09 +0000
I changed the example group to &#8220;wireshark&#8221; and mentioned Gentoo, Debian, and Ubuntu.

### Comment by Balint on 2010-02-17 10:28:51 +0000
It would also make sense to use groupadd -g -r wireshark instead of groupadd -g wireshark to make the new group a system group. That would match and nicely coexist with Debian&#8217;s and Ubuntu&#8217;s installation method.