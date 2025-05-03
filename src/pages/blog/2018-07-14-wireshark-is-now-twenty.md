---
title: Wireshark Is Now Twenty
author: Gerald Combs
type: post
date: 2018-07-14T20:31:21+00:00
url: /2018/07/wireshark-is-now-twenty/
categories:
  - Uncategorized

---
Twenty years ago today I announced Ethereal 0.2.0, which marks the first public release of what is now Wireshark. The release was an attempt at two things: to create an interactive protocol analyzer for Linux and Solaris so that I could do my job better, and to give back to the open source community. As it turns out the second goal had a huge effect on the first one. After the initial release developer and user communities quickly formed. Different people had different goals such as support for other platforms and protocols, troubleshooting in specific environments, education, product development, network forensics, and so on. After a while things settled down to a single goal:

_To help as many people as possible understand their networks as much as possible._

As goals go that&#8217;s pretty broad and implies a lot of work. Open source project hosting services didn&#8217;t exist in 1998 so in the olden days [we pretty much ate sand][1]. For example, I made thirty releases in the first year. Twenty of them were first two months. That&#8217;s because _I was our revision control system_<sup>1</sup>. Contributors would send me patches, I&#8217;d apply them to my source tree and then make a release. Everyone would then sync their source directories with the new release. Fortunately we stopped doing that in short order. Other parts of the project followed similar paths. The first Windows packages were ZIP files with no capture driver. Our first web server was a 40 MHz SPARCstation IPX with 64 MB of RAM. We inflicted X11 on our macOS users far longer than we should have.

The project grew from those humble beginnings to what is today â€“ the world&#8217;s most popular network protocol analyzer. The goal is still there, and many people and organizations are helping us achieve it. [We have a wonderful sponsor in Riverbed][2], which pays my salary, provides our infrastructure, and sponsors SharkFest, our developer and user conference<sup>2</sup>. It&#8217;s managed by Janice Spampinato, who does a spectacular job of making sure our community can share its knowledge face to face in a welcoming environment.Â Speaking of SharkFest, [we&#8217;re having three of them this year][3]! Laura Chappell does a correspondingly spectacular job with [Wireshark University][4], educating users throughout the year. Our user and developer community is second to none in its expertise, knowledge, and willingness to help.

I could not be more proud of what we&#8217;ve accomplished and look forward to the challenges and opportunities. On behalf of the Wireshark development team, thank you for your support.

* * *

1. Never, ever do this. If you want to start a project, just commit your code to GitLab. Or GitHub. Or BitBucket. Or anything else that doesn&#8217;t involve manual patching.

2. If your career involves looking at packets you should maybe show up once in a while.

 [1]: https://www.youtube.com/watch?v=Wgn9fAymS2g
 [2]: https://www.riverbed.com/products/steelcentral/index.html
 [3]: https://sharkfestus.wireshark.org/
 [4]: https://www.wiresharktraining.com/