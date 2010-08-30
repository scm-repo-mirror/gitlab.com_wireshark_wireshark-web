sticky = 0

headline = "Wireshark 1.4.0, 1.2.11, and 1.0.16 Released"

article = '''\

Wireshark 1.4.0, 1.2.11, and 1.0.16 have been released. Installers for Windows,
Mac OS X 10.5.5 and above (Intel and PPC), and source code are now available. 
</p>

<h4>New in 1.4.0</h4>

<ul>

<li>
    The packet list internals have been rewritten and are now more
    efficient.
</li>

<li>
    Columns are easier to use. You can add a protocol field as a column
    by right-clicking on its packet detail item, and you can adjust
    some column preferences by right-clicking the column header.
</li>

<li>
    Preliminary Python scripting support has been added.
</li>

<li>
    Many memory leaks have been fixed.
</li>

<li>
    Wireshark 1.4 does not support Windows 2000. Please use
    Wireshark 1.2 or 1.0 on those systems.
</li>

<li>
    Packets can now be ignored (excluded from dissection), similar to
    the way they can be marked.
</li>

<li>
    Manual IP address resolution is now supported.
</li>

<li>
    Columns with seconds can now be displayed as hours, minutes and
    seconds.
</li>

<li>
    You can now set the capture buffer size on UNIX and Linux if you have
    libpcap 1.0.0 or greater.
</li>

<li>
    TShark no longer needs elevated privileges on UNIX or Linux to list
    interfaces. Only dumpcap requires privileges now.
</li>

<li>
    Wireshark and TShark can enable 802.11 monitor mode directly if you
    have libpcap 1.0.0 or greater.
</li>

<li>
    You can play RTP streams directly from the RTP Analysis window.
</li>

<li>
    Capinfos and editcap now respectively support time order checking
    and forcing.
</li>

<li>
    Wireshark now has a "jump to timestamp" command-line option.
</li>

<li>
    You can open JPEG files directly in Wireshark.
</li>

</ul>

<p>
For a complete list of changes, please refer to the
<a href="/docs/relnotes/wireshark-1.4.0.html">1.4.0 release notes</a>.
</p>

<h4>In 1.2.11 and 1.0.16</h4>

A DLL hijacking bug described in
<ulink url="http://www.microsoft.com/technet/security/advisory/2269637.mspx">Microsoft
Security Advisory 2269637</ulink> has been fixed. See the <a href="/security/">security
advisories</a> and <a href="/docs/relontes/">release notes</a> for more details.

<p>

Official releases are available right now from the
<a href="../download.html">download page</a>.

'''
