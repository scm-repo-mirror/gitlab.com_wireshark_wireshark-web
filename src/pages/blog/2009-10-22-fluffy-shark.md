---
title: Fluffy Shark
author: Gerald Combs
type: post
date: 2009-10-22T20:12:17+00:00
url: /2009/10/fluffy-shark/
categories:
  - Pictures
tags:
  - fluffy

---
Reader Ro sent in the following pictures:

<div id='gallery-1' class='gallery galleryid-240 gallery-columns-3 gallery-size-thumbnail'>
  <dl class='gallery-item'>
    <dt class='gallery-icon portrait'>
      <a href='https://blog.wireshark.org/2009/10/fluffy-shark/shark-recursion/'><img loading="lazy" decoding="async" width="113" height="150" src="https://blog.wireshark.org/wp-content/uploads/2009/10/shark-recursion.jpg" class="attachment-thumbnail size-thumbnail" alt="" /></a>
    </dt>
  </dl>
  
  <dl class='gallery-item'>
    <dt class='gallery-icon landscape'>
      <a href='https://blog.wireshark.org/2009/10/fluffy-shark/shark-recursion-2/'><img loading="lazy" decoding="async" width="150" height="113" src="https://blog.wireshark.org/wp-content/uploads/2009/10/shark-recursion-2.jpg" class="attachment-thumbnail size-thumbnail" alt="" /></a>
    </dt>
  </dl>
  
  <br style='clear: both' />
</div>

[See the complete set at Flickr][1]. The shark-with-a-tube-of-frosting frightens and confuses me.

 [1]: http://www.flickr.com/photos/43707902@N04/sets/72157622485731109/

## Comments

### Comment by maddy on 2009-10-27 12:00:08 +0000
I have the wireshark analyzer installed on my laptop, when I start to capture interface packets, It shows me my entire network/subnet desktop packets, which are not belongs to my ip also.

My pc ip is 10.173.X.34 but you can see the other desktop traffic also.which is not related to my laptop. Can you please help me why this is happening?

### Comment by Gerald Combs on 2009-10-28 11:44:57 +0000
That sounds like what you should normally see when you capture on a LAN connected via a hub. Even in a switched environment you will see spillover from time to time, such as broadcast or multicast packets, or unicast packets to destinations that the switch hasn&#8217;t yet learned. 

I&#8217;m hoping to have a video out in the next few weeks that shows what happens when you capture on hubs vs switches. Hopefully it will explain what you&#8217;re seeing.