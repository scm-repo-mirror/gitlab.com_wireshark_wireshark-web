<script src="tntnames.js"></script>
<script type="text/javascript">

function randX(string) {
    // Wiggle room
    wiggle = 20 - string.length;
    if (wiggle < 0) { wiggle = 0; }
    return Math.round(Math.random() * wiggle);
}

function randY() {
    return (Math.random() * 100) - 80;
}

function randGray () {
    level = (Math.random() * 150) + 40;
    hexLvl = (level).toString(16);
    hexLvl = hexLvl.substring(0,2);
    return '#' + hexLvl + hexLvl + hexLvl + ';'
}

function randSize() {
    size = Math.abs((Math.random() * 6) + 9);
    return size + 'px';
}

function link(){
    window.location.href="http://www.cacetech.com/products/airpcap.htm?utm_source=Wireshark&amp;utm_medium=banner&amp;utm_term=vertical&amp;utm_campaign=Airpcap";

}

function showNames() {
    var tnDiv = document.getElementById("tntnames");
    var tnContent = "";

    for (i = 0; i < tntnames.length; i++) {
        tnContent += '<span style="color: ' + randGray() + '; font-size: ' +
	randSize() + ';">' + tntnames[i] + '</span>\n';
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
      <td align="center"><b style="font-size: 14px;">All the tools you need on one CD</b></td>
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
