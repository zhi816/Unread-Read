"""依 books/NN-<key>.md 的「生圖資料」yaml 區塊產生 09 系統的海報、橫幅、書籤提示詞。

用法：python3 prompts/tools/gen_prompts.py <輸出資料夾> [key ...]
- 每本書的提示詞寫到 <輸出資料夾>/<key>/poster-1..8.txt、banner-1..6.txt、bookmarks-1..3.txt。
- 學習圖卡內文太長且每張不同，由 md 第四節逐字整理成提示詞，不由本腳本產生。
- 外國作者只寫 author_en（不寫中文譯名），author_zh 留空或省略。
- 不依賴 PyYAML：只支援 `key: 值`、`key: [a, b]` 與 `  - 項目` 三種寫法。
"""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def load(md):
    t = open(md, encoding='utf-8').read()
    m = re.search(r'## 五、生圖資料.*?```yaml\n(.*?)```', t, re.S)
    if not m: return None
    d, cur = {}, None
    for line in m.group(1).splitlines():
        line = re.sub(r'\s+#.*$', '', line) if not line.strip().startswith('- ') else line
        if not line.strip(): continue
        if line.startswith('  - ') or line.startswith('- '):
            d[cur].append(line.split('- ', 1)[1].strip()); continue
        k, v = line.split(':', 1); k, v = k.strip(), v.strip()
        if v == '': d[k] = []; cur = k
        elif v.startswith('['): d[k] = [x.strip() for x in v[1:-1].split(',')]
        else: d[k] = v.strip('"')
    b = dict(zh=d['zh'], en=d['en'], azh=d.get('author_zh') or d['author_en'], aen=d['author_en'], no=d['no'], color=d['color'],
             cname=d['color_name'], giant=d['giant'], q=d['question'], split=tuple(d['split']), motifs=d['motifs'])
    b['pair'] = d.get('pair', b['motifs'][min(3, len(b['motifs']) - 1)])
    return d['key'], b

STYLE = ('【統一風格】純白底 #FFFFFF；所有圖形由平滑、等距、互不交叉的純黑細線構成（等高線場，主體由同一組線條彎曲浮現，沒有外輪廓線）；'
         '唯一重點色 {color}（{cname}），只用在 3 到 5 條關鍵線或一個巨字上，不可加其他顏色或色塊。中文用修長銳利的明體，巨字用極粗黑體；英文用瑞士無襯線體；編號用等寬字。'
         '沒有尖角、鋸齒、實心黑塊、陰影排線、漸層、立體光澤、照片質感、寫實五官。附圖只沿用線條畫法與色彩，不要沿用附圖版面，也不要複製附圖上的任何文字。'
         '畫面只能出現下面【文字】列出的字，逐字照抄；不得印出比例、色碼、版型名稱或任何設計術語。請直接生成圖片。')
def poster(b, i):
    m = b['motifs'][i % len(b['motifs'])]
    L = [
     f'線場主體（{m}）出血佔約三分之二畫面；巨大的極粗黑體「{b["giant"]}」以實心黑壓在線場上，線條碰到字形時斷開留細白縫，字可被畫框裁掉一小部分；右側 25% 寬、貫穿全高的純白欄（線條在欄邊整齊截止），欄內由上而下：直排明體「{b["zh"]}」、英文「{b["en"]}」、「{b["azh"]}」「{b["aen"]}」、核心提問「{b["q"]}」，欄底等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'主體（{m}）置中、佔畫面中央；巨字「{b["giant"]}」拆成兩字分置畫面最上方與最下方、都從畫框邊緣出血；左側直排小字「{b["zh"]}」與「{b["azh"]}」，右側水平小字「{b["en"]}」「{b["aen"]}」與「{b["q"]}」，右下角等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'巨大的極粗黑體「{b["giant"]}」橫跨畫面頂部、上緣出血；主體（{m}）從畫面底部湧起，浪頂線條壓過巨字下緣（線條在字邊斷開）；左下白處明體「{b["zh"]}」「{b["en"]}」，右下小字「{b["azh"]}」「{b["aen"]}」，中段一句「{b["q"]}」，底部等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'主體（{m}）偏左下並從左緣出血；數條線的末端旁以極小數字標註 01、02、03、04、05，像放射狀的刻度；右上角直排明體「{b["zh"]}」與小字「{b["azh"]}」，右下水平小字「{b["en"]}」「{b["aen"]}」「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'一條寬的線場帶（{m}）從左下角斜向貫穿到右上角，兩側留白；左上留白處水平排明體「{b["zh"]}」與英文「{b["en"]}」，右下留白處水平排「{b["azh"]}」「{b["aen"]}」「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'畫面上半純白、下半是線場（{m}）；巨大的極粗黑體「{b["giant"]}」跨在上下交界，上半在白底、下半壓在線場上（線條斷開留白縫）；上半左側明體「{b["zh"]}」「{b["en"]}」，右上小字「{b["azh"]}」「{b["aen"]}」，底部白邊內「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'像一張科學圖表：主體（{m}）佔畫面中央偏右，旁邊有極細黑色引線、虛線點陣與小數字 01、02、03 標註關鍵位置；左上角明體「{b["zh"]}」，其下「{b["en"]}」，左下「{b["azh"]}」「{b["aen"]}」「{b["q"]}」，右下等寬「{b["no"]}  STATUS: UNREAD」。',
     f'線場（{m}）佔滿整個畫面；巨大的「{b["giant"]}」兩字是白色負形，黑色線條繞著字形流動把字包出來；底部一條細白帶內水平排「{b["zh"]}」「{b["en"]}」「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」，頂部白邊小字「{b["q"]}」。']
    txt = f'{b["giant"]}、{b["zh"]}、{b["en"]}、{b["azh"]}、{b["aen"]}、{b["q"]}、{b["no"]}  STATUS: UNREAD、數字 01–05'
    return f'請生成一張直式單書海報圖片，比例 2:3。\n\n構圖：{L[i]}\n\n【文字】只能出現：{txt}。\n\n' + STYLE.format(**b)
def banner(b, i):
    m = b['motifs'][i % len(b['motifs'])]
    L = [
     f'上方約 60% 是線場（{m}），左右與上緣出血；下方約 40% 純白；巨大的極粗黑體「{b["giant"]}」橫排，上半壓在線場上、下半落在白帶中，從左下出血；白帶右側「{b["zh"]}」「{b["en"]}」「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'左側 30% 純白欄：明體「{b["zh"]}」、英文「{b["en"]}」、「{b["azh"]}」「{b["aen"]}」、等寬「{b["no"]}  STATUS: UNREAD」；右側 70% 是線場主體（{m}），在白欄邊界整齊截止並從右緣出血。',
     f'主體（{m}）位於畫面正中；巨字「{b["giant"]}」拆成兩字分置畫面左右兩端並從邊緣出血；中下方小字「{b["zh"]}」「{b["en"]}」「{b["azh"]}」，右下等寬「{b["no"]}  STATUS: UNREAD」。',
     f'線場由左到右逐漸變化（左端平靜整齊、右端轉成{m}），佔滿畫面上方三分之二；左下白處明體「{b["zh"]}」「{b["en"]}」，右下小字「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'畫面左右兩側各有一個主體彼此相對（{b["pair"]}），中間留白；中間上方明體「{b["zh"]}」與「{b["en"]}」，中間下方小字「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'畫面下方三分之一是全景、低平的水平浮雕線場（{m}），左右出血；上方大量留白；左下角明體「{b["zh"]}」與小字「{b["azh"]}」，右上角極小英文「{b["en"]}」與等寬「{b["no"]}  STATUS: UNREAD」。']
    txt = f'{b["giant"]}、{b["zh"]}、{b["en"]}、{b["azh"]}、{b["aen"]}、{b["no"]}  STATUS: UNREAD'
    return f'請生成一張橫式單書橫幅圖片，比例 16:9。\n\n構圖：{L[i]}\n\n【文字】只能出現：{txt}。\n\n' + STYLE.format(**b)
def bookmarks(b, i):
    m = b['motifs']
    S = [
     [f'上半完全留白，中央直排大的明體「{b["zh"]}」與小字「{b["azh"]}」；下半是從底邊湧起的線場（{m[0]}），浪頂平順收住；底部等寬小字「{b["no"]}  STATUS: UNREAD」。',
      f'線場（{m[1]}）從底部長上來，一道浪峰往上拔高到頂邊出血；左側留白處中英錯落的標題組：大的明體「{b["split"][0]}」「{b["split"][1]}」上下錯開，之間夾小號英文「{b["en"]}」；右下小字「{b["azh"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
      f'巨大的粗黑「{b["zh"]}」直排縱貫全長，線場（{m[2]}）在字後流動、碰到字形斷開留白縫；右緣極細直排小字「{b["azh"]}」，底部等寬小字「{b["no"]}  STATUS: UNREAD」。'],
     [f'線場從頂邊垂落、也從底邊湧起，中段留一條橫向白帶，帶中直排明體「{b["zh"]}」與小字「{b["azh"]}」；底部等寬小字「{b["no"]}  STATUS: UNREAD」。',
      f'票券式：四周細白邊內一個極細黑線框；框內上方 65% 是線場（{m[3]}），下方 35% 白色資訊區以細橫線分三格：粗黑「{b["zh"]}」、小字「{b["azh"]}」、等寬「{b["no"]}  STATUS: UNREAD」。',
      f'沿左緣由下往上旋轉 90 度、縱貫全長的大號英文粗字「{b["en"].upper()}」；右側是線場（{m[0]}）；右上角直排明體「{b["zh"]}」與小字「{b["azh"]}」，底部等寬「{b["no"]}  STATUS: UNREAD」。'],
     [f'線場（{m[1]}）佔滿書籤，中央讓出一塊白色區域放直排明體「{b["zh"]}」，被線條環繞；底部小字「{b["azh"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
      f'極簡：只有約二十條稀疏的線，輕輕彎曲，其中一條是重點色；大量留白；左上直排小的明體「{b["zh"]}」與更小的「{b["azh"]}」，底部等寬「{b["no"]}  STATUS: UNREAD」。',
      f'上方線條極密、往下逐漸稀疏平順（{m[2]}）；底部留白放大的明體「{b["zh"]}」與小字「{b["azh"]}」，最底部等寬「{b["no"]}  STATUS: UNREAD」。']]
    l, c, r = S[i]
    return (f'請生成一張正方形圖片（比例 1:1），畫面等分成左、中、右三條直立的細長書籤，每條寬高比 1:3，三條之間留一樣寬的純白間隔，四周也留純白邊；整張只有書籤本身，不要桌面或陰影。三張同書同風格、排版各不相同。\n\n'
            f'左：{l}\n中：{c}\n右：{r}\n\n【文字】只能出現：{b["zh"]}、{b["split"][0]}、{b["split"][1]}、{b["en"]}、{b["en"].upper()}、{b["azh"]}、{b["no"]}  STATUS: UNREAD。\n\n') + STYLE.format(**b)

def dedupe(t):
    """外國作者不寫中文譯名時 azh == aen，把相鄰重複的「X」「X」與、X、X 收成一個。"""
    t = re.sub(r'(「[^「」]+」)(\s*)\1', r'\1', t)
    return re.sub(r'、([^、。]+)、\1(?=[、。])', r'、\1', t)

def main():
    out = sys.argv[1]; only = sys.argv[2:]; n = 0
    for md in sorted(glob.glob(os.path.join(ROOT, 'books', '[0-9][0-9]-*.md'))):
        r = load(md)
        if not r: continue
        key, b = r
        if only and key not in only: continue
        d = os.path.join(out, key); os.makedirs(d, exist_ok=True)
        for i in range(8): open(f'{d}/poster-{i+1}.txt', 'w', encoding='utf-8').write(dedupe(poster(b, i))); n += 1
        for i in range(6): open(f'{d}/banner-{i+1}.txt', 'w', encoding='utf-8').write(dedupe(banner(b, i))); n += 1
        for i in range(3): open(f'{d}/bookmarks-{i+1}.txt', 'w', encoding='utf-8').write(dedupe(bookmarks(b, i))); n += 1
        print(key, 'ok')
    print(n, 'prompts')

if __name__ == '__main__':
    main()
