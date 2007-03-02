<script src="http://www.wireshark.org/ads/tntnames.js"></script>
<script type="text/javascript">

function link(){
    window.location.href="http://www.cacetech.com/products/toolkit.htm?utm_source=Wireshark&amp;utm_medium=banner&amp;utm_term=vertical&amp;utm_campaign=Toolkit";
}

function randGray (weight) {
    level = Math.round((Math.random() * 150) + 40);
    hexLvl = (level).toString(16);
    if (weight > 1) {
        return '#00009f'
    } else {
        return '#' + hexLvl + hexLvl + hexLvl
    }
}

function randSize(weight) {
    if (weight > 1) {
        return '16px; font-weight: bold'
    }
    size = Math.round((Math.random() * 6) + 9);
    return size + 'px';
}

function showNames() {
    var tnDiv = document.getElementById("tntnames");
    var tnContent = "";

    for (i = 0; i < tntnames.length; i++) {
	name = tntnames[i].name
	weight = tntnames[i].weight
        tnContent += '<span style="color: ' + randGray(weight) +
	'; font-size: ' + randSize(weight) + ';">' + name +
	'</span>\n';
    }

    document.write(tnContent);
}

</script>



<table width="160" height="600" border="0" onclick="link()" onmouseover="this.style.cursor='pointer'" cellspacing="1" bordercolor="#FFFFCC" bgcolor="#EEEEEE">
  <caption></caption>
  <tbody>
    <tr>
      <td align="center"><b style="font-size: 20px;">The Network Toolkit</b></td>
    </tr>
    <tr>
      <td align="center"><b style="font-size: 14px;">All the tools you need in one place</b></td>
    </tr>
    <tr>
      <td align="center">
        <script type="text/javascript">showNames();</script>
      </td>
    </tr>
    <tr>
      <td align="center"><u><font color="#0000FF">Click
        to find out more</font></u></td>
    </tr>
    <tr>
      <td valign="bottom"><img alt="CACE Logo"
        src="http://www.winpcap.org/images/cace_logo.gif" border="0" /></td>
    </tr>
  </tbody>
</table>
