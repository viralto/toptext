"""Run python3 tests/test_gif.py and open the printed file in a foreground browser tab.
The heading changes to PASS after preview, download, caption bar and still-image checks.
No network, production settings or downloads are required for the test.
"""
from pathlib import Path
from tempfile import mkdtemp

source = (Path(__file__).resolve().parents[1] / "index.html").read_text()
source = source.replace("  load();", "  // Use default settings for this test.")
marker = "\n})();\n</script>"
assert source.count(marker) == 1
checks = r"""
const report=s=>{document.title=s;document.querySelector('h1').textContent=s;console.log(s)};
(async()=>{
const file=(s,type)=>new File([Uint8Array.from(atob(s),c=>c.charCodeAt(0))],"input",{type});
const assert=(v,m)=>{if(!v)throw Error(m)};
await loadFile(file('R0lGODlh8ACgAIEAAAAAAP8AAAAAAAAAACH/C05FVFNDQVBFMi4wAwEDAAAh+QQFBgAAACwAAAAA8ACgAAAI/wABCBxIsKDBgwgTKlzIsKHDhxAjSpxIsaLFixgzatzIsaPHjyBDihxJsqTJkyhTqlzJsqXLlzBjypxJs6bNmzhz6tzJs6fPn0CDCh1KtKjRo0iTKl3KtKnTp1CjSp1KtarVq1izat3KtavXr2DDih1LtqzZs2jTql3Ltq3bt3Djyp1Lt67du3jz6t3Lt6/fv4ADCx5MuLDhw4gTK17MuLHjx5AjS55MubLly5gza97MubPnz6BDix5NurTp06hTq17NurXr17Bjy55Nu7bt27hzVw3Au7fv38CD99Z9Ubjx476JW0TOXLjyis2jJ38+Ubp16tWtR8cuUft27hC9N44HH148cvIPzZ9H31D9cfbt3TuHv1D+fPoJ7QfHr1A/cP75+TcdgAYJOCCBBBk4HIIFKcgbgxBGKOGEFFZo4YUYZqjhhhx26OGHIIYo4ogklmjiiSimqOKKLLbo4oswxijjjDTWaOONOOao44489ujjj0AGKeSQRBZp5JFIJqnkkkw26eSTUEYp5ZRUAhUQACH5BA0NAAAALAoASABRABMAgQAAAP8AAAAAAAAAAAh3AAEIHEiwoMGDCBMWDMCwocOHECM2VEixokWCEjNqdHixo8eFG0NG/Eiyo8iTHEuqVIiy5cqXB1uihElzoMyTNWveFJmT5s6QPWH+3Bj05VCNRVcezZhU5VKJTUs+HRn141SIVa1eTZn14lauXSt+nRjW4liGAQEAIfkECREAAAAsPABIAFEAEwCBAAAA/wAAAAAAAAAACHcAAQgcSLCgwYMIExYMwLChw4cQIzZUSLGiRYISM2p0eLGjx4UbQ0b8SLKjyJMcS6pUiLLlypcHW6KESXOgzJM1a94UmZPmzpA9Yf7cGPTlUI1FVx7NmFTlUolNSz4dGfXjVIhVrV5NmfXiVq5dK36dGNbiWIYBAQAh+QQJGQAAACwAAAAA8ACgAIEAAAD/AAAAAAAAAAAI/wABCBxIsKDBgwgTKlzIsKHDhxAjSpxIsaLFixgzatzIsaPHjyBDihxJsqTJkyhTqlzJsqXLlzBjypxJs6bNmzhz6tzJs6fPn0CDCh1KtKjRo0iTKl3KtKnTp1CjSp1KtarVq1izat3KtavXr2DDih1LtqzZs2jTql3Ltq3bt3Djyp1Lt67du3jz6t3Lt6/fv4ADCx5MuLDhw4gTK17MuLHjx5AjS55MubLly5gza97MubPnz6BDix5NurTp06hTq17NurXr17Bjy55Nu7bt27hz644ZoLfv38CDC/e92+Lw48h/F6+YvPnw5RSdS1cOXeL069WtX5eePeJ27t0ffo53Hl78+OTlHZ5Hn57heuTt3b9/Hl/hfPr1Ed4Xnj/h/uD96fcfdQEWNCCBBQ50IHEJErRgbw1GKOGEFFZo4YUYZqjhhhx26OGHIIYo4ogklmjiiSimqOKKLLbo4oswxijjjDTWaOONOOao44489ujjj0AGKeSQRBZp5JFIJqnkkkw26eSTUEYp5ZRU2hUQADs=','image/gif'));
assert(animation && $("#downloadBtn").textContent==="Download GIF","load "+$("#toast").textContent);
B[0].text="HELLO";B[1].text="WORLD";S.bar="off";render();
let seen=new Set();
for(let i=0;i<15;i++){seen.add(canvas.toDataURL());await new Promise(r=>setTimeout(r,55));}
assert(seen.size>=3,"preview "+seen.size);
let blob;saveBlob=(b,n)=>{blob=b;assert(n.endsWith('.gif'),'name')};
await downloadAnimation();
const bytes=new Uint8Array(await blob.arrayBuffer()),r=new GifReader(bytes);
assert(r.loopCount()===3&&r.numFrames()===4,"loop");
const p=player(r);
for(let i=0;i<4;i++){
 assert(p.next()===[6,13,17,25][i],"delay");
 const c=p.surface.getContext("2d");
 assert(c.getImageData(20+i*50,80,1,1).data[0]>200,"motion");
 assert(c.getImageData(0,0,1,1).data[3]===0,"alpha");
 assert(c.getImageData(0,0,240,60).data.some(x=>x),"caption");
}
S.bar="split";
const bars=new GifReader(new Uint8Array(await (await animatedBlob(animation.reader,()=>{})).arrayBuffer()));
assert(bars.height>160,"bars");
await loadFile(file('iVBORw0KGgoAAAANSUhEUgAAAPAAAACgCAYAAAAy2+FlAAAA5klEQVR4nO3TsQ2AMBAEQZv+ewaJCrATa8WMPvzgkh0DAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAYM38+ni/d8Zc2Al/cp0eAOwTMIQJGMIEDGEChjABQ5iAIUzAECZgCBMwhAkYwgQMYQKGMAFDmIAhTMAQJmAIEzAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAMNIeltkCJjRqVpcAAAAASUVORK5CYII=','image/png'));
assert(!animation&&$("#downloadBtn").textContent!=="Download GIF"&&renderExport("png").width===240,"still");
report("PASS");
})().catch(e=>report('FAIL '+e.message+' '+e.stack));
"""
out = Path(mkdtemp()) / "caption-test.html"
out.write_text(source.replace(marker, "\n" + checks + marker))
print(out.as_uri())
