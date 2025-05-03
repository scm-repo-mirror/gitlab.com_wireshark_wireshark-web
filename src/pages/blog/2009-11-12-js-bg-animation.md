---
title: Javascript Background Animation
author: Gerald Combs
type: post
date: 2009-11-13T05:11:26+00:00
url: /2009/11/js-bg-animation/
categories:
  - Tip
tags:
  - javascript
  - not-wireshark-related

---
The Windows 7 taskbar does this nifty little background animation when you mouse over an open application&#8217;s icon. I wanted to see if the effect could be duplicated on a web page.

Suppose we have a couple of inline elements:

 <span style="color: #000080;"></span>

<pre>&lt;div&gt;
  &lt;img class="bgmove" src="wsbadge-empty.png"&gt;
&lt;/div&gt;</pre>

 <span style="color: #000080;"></span>

<pre>&lt;h1&gt;
  &lt;span class="bgmove"&gt;Packets!&lt;/span&gt;
&lt;/h1&gt;</pre>

The image is mostly transparent:

<img loading="lazy" decoding="async" class="alignnone size-full wp-image-280" title="wsbadge-empty" src="https://blog.wireshark.org/wp-content/uploads/2009/11/wsbadge-empty.png" alt="wsbadge-empty" width="186" height="64" /> 

We have a background that&#8217;s slightly larger than our elements, which lets us position it using negative offsets:

<img loading="lazy" decoding="async" class="alignnone size-full wp-image-281" title="wsbadge-bg" src="https://blog.wireshark.org/wp-content/uploads/2009/11/wsbadge-bg.png" alt="wsbadge-bg" width="279" height="95" /> 

 <span style="color: #008000;"></span>

<pre>.bgmove {
  background-image: url('wsbadge-bg.png');
  background-repeat: no-repeat;
  background-position: -50px -20px;
}</pre>

jQuery lets us do two important things: track mouse motion and determine an element&#8217;s dimensions. This lets us shift the backround around when we mouse over each element:

 <span style="color: #808000;"></span>

<pre>$(document).ready(function(){
  $("div img.bgmove").pngFix();
    $(".bgmove").mousemove(function(e){
    var elWidth = $(e.target).outerWidth();
    var elHeight = $(e.target).outerHeight();
    var bgWidth = 279;
    var bgHeight = 95;
    var x = e.pageX - this.offsetLeft;
    var y = e.pageY - this.offsetTop;
    //var offX = -1 * (x * (bgWidth - elWidth) / elWidth);  // Against the mouse
    var offX = (x * (bgWidth - elWidth) / elWidth) - (bgWidth - elWidth);  // With the mouse
    var offY = -1 * (y * (bgHeight - elHeight) / elHeight); // Against the mouse
    //var offY = (y * (bgHeight - elHeight) / elHeight) - (bgHeight - elHeight);  // With the mouse
    bgPos = offX + 'px ' + offY + 'px';
    this.style.backgroundPosition = bgPos;
    });
})</pre>

You can see it all in action [on the demo page][1]. Combining this with [jQuery animation][2] is left as an exercise for the reader. The effect works in Firefox, Safari, Chrome, and IE 7+. IE 6 has trouble with the transparent PNG.

 [1]: http://www.zing.org/bgmove.html
 [2]: http://snook.ca/archives/javascript/jquery-bg-image-animations/