---
title: Troubleshooting the hidden dangers of TCP’s Nagle algorithm and delayed acknowledgement
author: Hansang Bae
type: post
date: 2013-01-11T23:58:10+00:00
url: /2013/01/troubleshooting-the-hidden-dangers-of-tcps-nagle-algorithm-and-delayed-acknowledgement/
categories:
  - Analysis
  - Protocols
  - Tip
  - Video

---
As we all know, TCP/IP is a great protocol suite.  However, there are times when it can become the bottleneck.  This is especially true if you use TCP/IP for real time transactions where small data sizes are the norm (think financial institutions).  In this session, I’ll show you why Nagle algorithm and delayed acknowledgement was developed.  But more importantly, I’ll highlight the unintended consequences when the two features interact – badly – with each other.  After watching this session, you will be able to spot the hidden dangers of using TCP/IP for real time transactions.   Enjoy, and as always, I would really appreciate your feedback and suggestions. Here is the video:

http://www.youtube.com/watch?v=2CMueBcQNtk&feature=share&list=PL18B4C1339C54900A

And as always, any and all feedback and suggestion are welcome.  Thank you and Enjoy!

Hansang Bae

## Comments

### Comment by credible58 on 2013-01-13 23:57:32 +0000
Great video, Hansang.

### Comment by Hansang Bae on 2013-01-14 12:53:06 +0000
@credible58, thank you! If you have any ideas for future sessions, by all means, please let me know.

### Comment by Jasper Bongertz on 2013-01-21 06:46:43 +0000
Nice presentation, Hansang, as usual. The only thing that I might have added to the slides would haven been an animation of what would be different **without** the push flags.

### Comment by Hansang Bae on 2013-01-21 07:17:54 +0000
Ah, good point. I removed some popup hints, quizzes etc. because youtube doesn&#8217;t support it. That would have been a good one, especially since I talk about it on the PPT. BTW, I just spent an hour anonymizing an upcoming CIFS troubleshooting scenario. What a pain that was! 🙂

### Comment by Andrew on 2013-01-23 12:52:27 +0000
Great presentation, you gave a very clear explanation of the rules on the message sequence chart that made understanding the actual packet trace easy. I also like that you made the packet trace available.

I&#8217;m left with one question though, why does packet #7 in the trace get to go immediately? This packet is only 226 bytes long so isn&#8217;t an MSS and there is unacknowledged data in flight (the bytes in #4, #5 and #6) so even though the Push bit is set in #7 my read of the Nagle rules on your slide #4 is that the only way #7 can be sent is if the Nagle override timeout expired? Yet the time between packet #7 and #6 is 16us which means the override timer cannot have expired. I&#8217;m presumably missing something though?

### Comment by Hansang Bae on 2013-01-24 16:20:17 +0000
Andrew,  
Give me a day or two. I&#8217;m on the road and will be back this weekend. I will reply when I&#8217;m back in the office. thanks

### Comment by Hansang Bae on 2013-01-29 13:06:52 +0000
Andrew,  
I&#8217;m glad you picked up on it. There are other small nuances in this trace that I didn&#8217;t get into . I didn&#8217;t delve into them just yet because this was more of an intro. 20/20 hindsight, I think it might have been better to tackle the bread and butter &#8220;nagle/delayed-ack&#8221; case first. But I&#8217;m very happy that you picked up on the fact that 10.10.10.10 probably has Nagle turned off. Another user Aaron also contacted me about packet #7! So I&#8217;m very happy that you guys are picking up on the small nuances of protocol analysis!

There are other oddities in the trace, and I may come back to it after a few more sessions.

### Comment by Hai Wanxue on 2013-01-30 01:28:40 +0000
Great session.  
I wrote something about TCP Nagle algorithm and Delayed ACK before in Chinese.  
<a href="http://wenku.baidu.com/view/fbfda71aa300a6c30c229f99.html" rel="nofollow ugc">http://wenku.baidu.com/view/fbfda71aa300a6c30c229f99.html</a>

### Comment by Hansang Bae on 2013-01-30 08:00:45 +0000
Hai,  
Thanks. Please feel free to download the presentation and pcap files and use it to your heart&#8217;s content! I see your presentation was much more thorough, was it for a class you were teaching? I can&#8217;t read it (if it was Korean, I could! 🙂 ) but I see enough TCP related acronyms to get the feel of it.

Thanks,

Hansang

### Comment by Hai Wanxue on 2013-01-30 18:49:59 +0000
Hansang,  
I am working at one company for technology consultant.  
Writing it only as case because I often encountered them at work.  
Thanks.

### Comment by Anonymous Coward on 2013-02-05 17:33:39 +0000
These retransmissions are killing me!

### Comment by Hansang Bae on 2013-02-05 21:23:25 +0000
That&#8217;s pretty funny, K! 🙂 Sorry folks, that&#8217;s a little insider joke!

### Comment by jaspreet on 2013-02-19 23:18:53 +0000
Very very knowledgeable video. thanks for all the efforts taken to create this good stuff!

### Comment by Hansang Bae on 2013-02-20 08:20:40 +0000
It&#8217;s my pleasure jaspreet! Glad you found it useful.

thnx

Hansang

### Comment by krishnayeddula on 2013-03-06 19:34:11 +0000
Superb Video. It does nothing but enhances the Zeal to learn. That bus example was simple yet powerful.

Hansang,  
People are thirsty here.Some more please.

### Comment by Hansang Bae on 2013-03-09 18:33:37 +0000
@krishnayeddula, @Cyril, @Beulah, @Money..  
Thank you. Another video will be coming out shortly. I&#8217;m glad that my passion for protocol analysis is coming through! 🙂