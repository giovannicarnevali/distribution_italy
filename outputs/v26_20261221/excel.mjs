import fs from 'node:fs/promises'
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool'
const tabs=JSON.parse(await fs.readFile('tmp/dati.json','utf8')), wb=Workbook.create(),font='Helvetica Neue',ink='#233B50'
const all=['Sintesi',...tabs.map(t=>t[0])].map(x=>wb.worksheets.add(x))
function base(sh,n,title,note,hdr){
 sh.showGridLines=false
 sh.getRange('A1').format.columnWidth=2.83203125
 const row=(i)=>sh.getRangeByIndexes(i-1,1,1,n)
 row(2).format.font={name:font,size:14,bold:true,color:ink}
 row(2).format.borders={bottom:{style:'thin',color:'#A9C3D0'}}
 row(2).format.rowHeight=24
 sh.getRange('B2').values=[[title]]
 sh.getRange('B3').values=[[sh.name]]
 sh.getRange('B5').values=[[note]]
 for(let j of [3,5])row(j).format.font={name:font,size:10,italic:j===5,color:'#336B87'}
 row(6).values=[hdr]
 row(6).format={fill:'#E3EDF2',font:{name:font,size:10,bold:true,color:ink},horizontalAlignment:'center',verticalAlignment:'center',rowHeight:14}
}
for(const [i,[name,title,note,rows]] of tabs.entries()){
 const sh=all[i+1],n=rows[0].length,h=rows.length-1
 base(sh,n,title,note,rows[0])
 const block=sh.getRangeByIndexes(6,1,h,n)
 block.values=rows.slice(1)
 block.format.font={name:font,size:10,color:ink}
 block.format.rowHeight=14
 for(let j=0;j<n;j++){
  const col=sh.getRangeByIndexes(6,j+1,h,1),val=rows.slice(1).map(r=>r[j]).filter(x=>x!=null)
  col.format.columnWidth=Math.max(16,rows[0][j].length*1.25+4,...val.map(x=>typeof x==='string'?x.length*1.05+4:0))
  if(val.every(x=>typeof x==='number')){
   col.setNumberFormat(val.every(Number.isInteger)?'0':val.some(x=>x!==0&&Math.abs(x)<.00001)?'0.0000E+00':'0.0000')
   col.format.horizontalAlignment='right'
  }
 }
 sh.freezePanes.freezeRows(6)
 sh.freezePanes.freezeColumns(2)
}
const sh=all[0]
base(sh,5,'Italia  |  Saldi settoriali e confronto tra fonti','Medie dei rapporti annuali in punti di PIL. La variazione è calcolata sui valori a piena precisione.',['Settore o grandezza','2001–2007','2014–2024','Variazione','Fonte'])
const defs=[['Società non finanziarie','D'],['Società finanziarie','E'],['Famiglie e ISP','H'],['Privato','K'],['Amministrazioni pubbliche','F'],['Economia nazionale','C'],['Privato per differenza','P'],['Conto corrente','R'],['Esportazioni nette','S']]
const body=sh.getRange('B7:F15')
body.format.font={name:font,size:10,color:ink}
body.format.rowHeight=14
sh.getRange('B7:B15').values=defs.map(x=>[x[0]])
sh.getRange('F7:F15').format.horizontalAlignment="center"
sh.getRange('F7:F15').values=defs.map((x,i)=>[i<6?'Eurostat su PIL AMECO':'AMECO'])
sh.getRange('C7:E15').formulas=defs.map(([label,col],j)=>[...[['48','54'],['61','71']].map(([a,b])=>'=AVERAGE(Saldi!'+col+a+':'+col+b+')'),'=D'+(7+j)+'-C'+(7+j)])
sh.getRange('C7:E15').setNumberFormat('+0.00;-0.00;0.00')
sh.getRange('B10:F10').format.fill='#DBE9F0'
sh.getRange('B10:F10').format.font={name:font,size:10,bold:true,color:ink}
for(const [i,w] of [36,18,18,18,30].entries())sh.getCell(0,i+1).format.columnWidth=w
sh.getRange('B17:B21').values=[['Come leggere le verifiche'],['Saldi e NuovoB9 usano edizioni diverse del PIL. Settori riporta i flussi in milioni di euro.'],['Radici e Rango confrontano Python e R. Ridotto contiene il sistema di quattro variabili del paper.'],['Markov distingue la replica del notebook dalle stime con più avvii. Turnover distingue le cessazioni d’ufficio.'],['Le celle vuote indicano dati mancanti o fuori campione. Le stime si aggiornano eseguendo gli script.']]
sh.getRange('B17:B21').format.font={name:font,size:10,color:ink}
sh.getRange('B17:F17').format.fill='#E3EDF2'
sh.getRange('A17').values=[['x']]
sh.getRange('A17').format.font={name:font,size:10,color:'#BED1DB'}
wb.recalculate()
const val=sh.getRange('C10:E10').values[0]
console.log(val)
if(Math.abs(val[1]-6.2898)>.0001)throw Error('totale')
const cell=all[1].getRange('K61'),save=cell.values[0][0]
cell.values=[[save+11]];wb.recalculate()
if(Math.abs(sh.getRange('D10').values[0][0]-val[1]-1)>1e-8)throw Error('test')
cell.values=[[save]];wb.recalculate()
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!',options:{useRegex:true,maxResults:3}})).ndjson.slice(0,200))
for(const [i,v] of all.entries()){
 const pic=await wb.render({sheetName:v.name,range:i?'A1:H9':'A1:F22',scale:i?.65:1,format:'png'})
 await fs.writeFile('tmp/'+i+'.png',new Uint8Array(await pic.arrayBuffer()))
}
await (await SpreadsheetFile.exportXlsx(wb)).save('Italia_v27.xlsx')

