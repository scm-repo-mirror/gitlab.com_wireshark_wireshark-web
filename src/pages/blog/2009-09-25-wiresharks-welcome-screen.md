---
title: Wireshark’s Welcome Screen
author: Gerald Combs
type: post
date: 2009-09-25T16:04:28+00:00
url: /2009/09/wiresharks-welcome-screen/
categories:
  - Tip

---
Wireshark 1.2 added a nifty welcome screen which lets you start capturing, load a capture file, get help, and lots of other things. At the very top of the screen we brag about our popularity.

You can change that message to anything you like.

### <!--more-->If you&#8217;re running Windows

  * Go to _About→Wireshark→Folders_.
  * Double-click on _Personal Configuration_.
  * Open _preferences_ with a text editor, such as Notepad. **Not** a word processor, such as Word. This is a plain text file. Notepad good. Word bad. Very, very bad.

### If you&#8217;re running OS X, Linux, or similar

  * Open _~/.wireshark/preferences_ in a text editor.

### Now that you&#8217;re deep in the bowels of your preferences file

  * Find the following block of text:

<pre style="padding-left: 30px;"><span style="color: #808080;"># Custom start page title.</span></pre>

<pre style="padding-left: 30px;"><span style="color: #0000ff;">gui.start_title:</span> The World's Most Popular Network Protocol Analyzer</pre>

<pre style="padding-left: 30px;"><span style="color: #808080;"># Show version in start page, can be useful in custom builds.</span></pre>

<pre style="padding-left: 30px;"><span style="color: #888888;"># TRUE or FALSE (case-insensitive).</span></pre>

<pre style="padding-left: 30px;"><span style="color: #0000ff;">gui.version_in_start_page:</span> FALSE</pre>

  * Change <span style="color: #0000ff;"><em>gui.start_title</em></span> to your custom message.
  * If you&#8217;d like the version to show up, change _<span style="color: #0000ff;">gui.version_in_start_page</span>_ to TRUE.
  * Save the file and exit your editor.
  * Restart or start Wireshark.

Et voilà:

<img loading="lazy" decoding="async" class="alignnone size-full wp-image-134" title="New title" src="https://blog.wireshark.org/wp-content/uploads/2009/09/New-title.png" alt="New title" width="447" height="107" />