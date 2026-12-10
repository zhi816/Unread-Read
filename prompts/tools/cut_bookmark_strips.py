# 把參考圖庫裡「一張畫布並排三張書籤」的圖切成三張單條，當單張 1:3 書籤的參考圖。
# 用法：python3 prompts/tools/cut_bookmark_strips.py <輸出資料夾> <圖檔> [<圖檔> ...]
# 只用 macOS 內建 sips 與純 Python：轉成 BMP 後找出中段兩道最寬的白色間隔，從間隔中線切開。
# 已是單條的圖（寬不到高的六成，例如 04-paradox-bookmarks-1-v1-s1.jpg）原樣複製到輸出資料夾。
import struct, subprocess, sys, os, tempfile
def load_bmp(p):
    d=open(p,'rb').read(); off=struct.unpack_from('<I',d,10)[0]; w,h=struct.unpack_from('<ii',d,18); bpp=struct.unpack_from('<H',d,28)[0]
    bp=bpp//8; row=(w*bp+3)&~3; return d,off,w,abs(h),bp,row
def cut(src,outdir):
    tmp=tempfile.mktemp(suffix='.bmp'); subprocess.run(['sips','-s','format','bmp',src,'--out',tmp],capture_output=True)
    d,off,w,h,bp,row=load_bmp(tmp)
    if w<h*0.6:
        o=os.path.join(outdir,os.path.basename(src)); subprocess.run(['cp',src,o]); os.remove(tmp); print(os.path.basename(src),'single strip, copied'); return [o]
    y0,y1=int(h*0.1),int(h*0.9); dark=[0]*w
    for y in range(y0,y1,2):
        base=off+y*row
        for x in range(w):
            i=base+x*bp
            if d[i]+d[i+1]+d[i+2]<600: dark[x]+=1
    white=[c==0 for c in dark]
    runs=[];x=0
    while x<w:
        if white[x]:
            s=x
            while x<w and white[x]: x+=1
            runs.append((s,x))
        else: x+=1
    inner=[r for r in runs if r[0]>w*0.15 and r[1]<w*0.85]
    gaps=sorted(sorted(inner,key=lambda r:r[1]-r[0])[-2:])
    if len(gaps)<2: print('FAIL',src,runs); return []
    edges=[0,(gaps[0][0]+gaps[0][1])//2,(gaps[1][0]+gaps[1][1])//2,w]
    name=os.path.splitext(os.path.basename(src))[0]; outs=[]
    for k in range(3):
        a,b=edges[k],edges[k+1]; o=os.path.join(outdir,f'{name}-s{k+1}.jpg')
        subprocess.run(['sips','--cropToHeightWidth',str(h),str(b-a),'--cropOffset','0',str(a),src,'--out',o],capture_output=True)
        outs.append(o)
    os.remove(tmp); print(name,w,h,'cuts',edges[1:3]); return outs
for s in sys.argv[2:]: cut(s,sys.argv[1])
