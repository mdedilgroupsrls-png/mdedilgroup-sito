// Uso: node crea_pdf.js <preventivo.html> <uscita.pdf>  (nella stessa cartella: logo-site.png e timbro-firma.png)
const {chromium}=require('playwright');const fs=require('fs');(async()=>{
const hd=`<div class="pg"><div class="hd"><div><img src="logo-site.png"><div class="t">MD EDIL GROUP</div><div class="t2">Impresa di costruzioni e ristrutturazioni<br><i>I dettagli fanno la differenza</i><br><b style="color:#fff">mdedilgroup.it</b></div></div>
<div class="az"><div class="n">MD EDIL GROUP S.R.L.S.</div><span>P. IVA</span>17112431006<br><span>INDIRIZZO</span>Via Monti Lepini 9, 00015 Monterotondo (RM)<br><span>TEL.</span>+39 328 214 5266<br><span>EMAIL</span>mdedilgroupsrls@gmail.com</div></div>`;
fs.writeFileSync(process.argv[2].replace(/\.html$/,'-n.html'),fs.readFileSync(process.argv[2],'utf8').replaceAll('__HD__',hd));
const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+require('path').resolve(process.argv[2].replace(/\.html$/,'-n.html')),{waitUntil:'networkidle'});
await p.pdf({path:process.argv[3],format:'A4',printBackground:true});await b.close()})();
