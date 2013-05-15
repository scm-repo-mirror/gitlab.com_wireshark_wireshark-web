<!-- MHonArc Resource File -->
<!-- $Id: date.mrc,v 1.4 2003/10/06 22:04:23 ehood Exp $
     Originally taken from the "date.mrc" example from the MHonArc
     distribution, written by Earl Hood <earl @ earlhood . com>
  -->
<!-- This resource file utilizes the day grouping feature of MHonArc
     to format the main index.
  -->

<!-- Set some general options -->
<spammode>

<!-- Taken from /usr/share/doc/mhonarc/examples/utf-8-encode.mrc -->
<TextEncode>
utf-8; MHonArc::UTF8::to_utf8; MHonArc/UTF8.pm
</TextEncode>

<!-- With data translated to UTF-8, it simplifies CHARSETCONVERTERS -->
<CharsetConverters override>
default; mhonarc::htmlize
</CharsetConverters>

<!-- Need to also register UTF-8-aware text clipping function -->
<TextClipFunc>
MHonArc::UTF8::clip; MHonArc/UTF8.pm
</TextClipFunc>

<idxfname>
index.html
</idxfname>

<FieldOrder>
from
date
</FieldOrder>

<otherindexes>
rss.mrc
</otherindexes>

<!--	Specify date sorting.  "sort" is a WML function, so we escape it
        out with an asterisk.
  -->
<*Sort>

<!--	Set USELOCALTIME since local date formats are used when displaying
	dates.
  -->
<UseLocalTime>

<!--    Define message local date format to print day of the week, month,
	month day, and year.  Format used for day group heading.
  -->
<MsgLocalDateFmt>
%B %d, %Y
</MsgLocalDateFmt>


<!--
  Main (index) pages look like:

  idxpgbegin
    listbegin
      daybegin
      litemplate
      dayend
      [ daybegin + litemplate + dayend ]
    listend
  idxpgend
-->

<!-- Begin main index page -->
<idxpgbegin>
{% extends 'layout.html' %}

{# $Id$

<wireshark:page-header page-title="$WS_CAPNAME$, $WS_MONTHNAME$ $WS_YEAR$" rss-title="$WS_CAPNAME$" rss-url="http://www.wireshark.org/lists/$WS_LISTNAME$.rss">
<wireshark:top-navbar>

<wireshark:left-column>

<wireshark:right-column-start>
#}

{% block title %}$WS_CAPNAME$, $WS_MONTHNAME$ $WS_YEAR${% endblock %}
{% set rss_title='$WS_CAPNAME$' %}
{% set rss_url='http://www.wireshark.org/lists/$WS_LISTNAME$.rss' %}

{% block content %}

<div class="row">
  <div class="col col-lg-8">
    <div class="ws-well">
      <div class="ws-well-heading">$WS_CAPNAME$, $WS_MONTHNAME$ $WS_YEAR$</div>

<div class="listmenu">
  <a href="$TIDXFNAME$">Thread Index</a>
  <a href="..">Other Months</a>
  <a href="/lists/">All Mailing Lists</a>
</div>
</idxpgbegin>

<!-- Begin message list.  Follows <idxpgbegin> -->
<ListBegin>
<table border=0>
</ListBegin>

<!-- Begin a day's message.  Follows <listbegin> -->
<DayBegin>
<tr><td colspan=4><strong>$MSGLOCALDATE$</strong></td></tr>
</DayBegin>

<!-- Message list entry.  Follows <daybegin> -->
<LiTemplate>
<tr valign=top>
<td>$MSGLOCALDATE(CUR;%H:%M)$</td>
<td><b>$SUBJECT$</b></td>
<td>$FROMNAME$</td>
<td>$NOTE$</td>
</tr>
</LiTemplate>

<!-- Close out a message list.  Follows last <dayend> -->
<ListEnd>
</table>
</ListEnd>

<!-- Close out a message index page. -->
<idxpgend>
  </div>{# ws-well #}
  </div>{# col-lg-8 #}

  <div class="col col-lg-4">

    {% include 'enhancements.html' %}

  </div>

</div>

{% endblock content %}
</idxpgend>


<!--
  Thread pages look like:

  tidxpgbegin
    thead
      tlitxt
      [ tlitxt ]
    tfoot
  tidxpgend
-->
<!-- Thread index page -->
<tidxpgbegin>
<wireshark:page-header page-title="$WS_CAPNAME$, $WS_MONTHNAME$ $WS_YEAR$" rss-title="$WS_CAPNAME$" rss-url="http://www.wireshark.org/lists/$WS_LISTNAME$.rss">
<wireshark:top-navbar>

<wireshark:left-column>

<wireshark:right-column-start>

<h1>$WS_CAPNAME$, $WS_MONTHNAME$ $WS_YEAR$</h1>

<div class="listmenu">
  <a href="$IDXFNAME$">Date Index</a>
  <a href="..">Other Months</a>
  <a href="/lists/">All Mailing Lists</a>
</div>
</tidxpgbegin>

<thead>
<table border=0>
<div class="list_thread">
<ul>
</thead>

<tfoot>
</ul>
</div>
</table>
</tfoot>

<tidxpgend>
<wireshark:right-column-end>
<wireshark:page-footer>
</tidxpgend>

<!-- Remove button decorations. -->

<prevbutton chop>
<a href="$MSG(PREV)$">Date Prev</a>
</prevbutton>

<prevbuttonia chop>
<span>Date Prev</span>
</prevbuttonia>

<nextbutton chop>
<a href="$MSG(NEXT)$">Date Next</a>
</nextbutton>

<nextbuttonia chop>
<span>Date Next</span>
</nextbuttonia>

<tprevbutton chop>
<a href="$MSG(TPREV)$">Thread Prev</a>
</tprevbutton>

<tprevbuttonia chop>
<span>Thread Prev</span>
</tprevbuttonia>

<tnextbutton chop>
<a href="$MSG(TNEXT)$">Thread Next</a>
</tnextbutton>

<tnextbuttonia chop>
<span>Thread Next</span>
</tnextbuttonia>

<msgpgbegin>
<wireshark:page-header page-title="$WS_CAPNAME$: $SUBJECTNA:100$" rss-title="$WS_CAPNAME$" rss-url="http://www.wireshark.org/lists/$WS_LISTNAME$.rss">
<wireshark:top-navbar>

<wireshark:left-column>

<wireshark:right-column-start>

<h1>$WS_CAPNAME$: $SUBJECTNA$</h1>
</msgpgbegin>

<toplinks>
      <div class="listmenu">
        <a href="$IDXFNAME$">Date Index</a>
        <a href="$TIDXFNAME$">Thread Index</a>
        <a href="..">Other Months</a>
        <a href="/lists/">All Mailing Lists</a>
      </div>
      <div class="listmenu">
        $BUTTON(PREV)$
        $BUTTON(NEXT)$
        $BUTTON(TPREV)$
        $BUTTON(TNEXT)$
      </div>
</toplinks>

<subjectheader>
<br>
</subjectheader>

<fieldsbeg>
<br>
</fieldsbeg>

<labelstyles>
-default-:b
</labelstyles>

<labelbeg>
<span></span>
</labelbeg>

<headbodysep>
<span></span>
</headbodysep>

<fldend>
<br>
</fldend>

<fieldsend>
<br>
</fieldsend>

<msgbodyend>
<div class="list_thread">
</msgbodyend>

<msgpgend>
</div>

<wireshark:right-column-end>
<wireshark:page-footer>
</msgpgend>
