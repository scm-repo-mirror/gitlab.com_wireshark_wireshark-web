<script src="/ads/tntnames.js"></script>
<script type="text/javascript">

function link(){
    window.location.href="http://www.cacetech.com/products/toolkit.htm?utm_source=Wireshark&amp;utm_medium=banner&amp;utm_term=vertical&amp;utm_campaign=Toolkit";
}

function randGray (weight) {
    level = Math.round((Math.random() * 150) + 40);
    hexLvl = (level).toString(13);
    if (weight > 1) {
        return '#00009f'
    } else {
        return '#' + hexLvl + hexLvl + hexLvl
    }
}

function randSize(weight) {
    if (weight > 1) {
        return '13px; font-weight: bold'
    }
    size = Math.round((Math.random() * 5) + 9);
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



<table width="728" height="90" border="0" onclick="link()" onmouseover="this.style.cursor='pointer'" cellspacing="1" bordercolor="#FFFFCC" bgcolor="#EEEEEE">
  <caption></caption>
  <tbody>
    <tr>
      <td align="center">
        <b style="font-size: 20px;">The<br>Network<br>Toolkit</b>
      </td>
      <td align="center">
        <script type="text/javascript">showNames();</script>
      </td>
    </tr>
  </tbody>
</table>
