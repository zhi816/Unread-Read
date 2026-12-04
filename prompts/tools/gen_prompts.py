"""依 books/NN-<key>.md 的「生圖資料」yaml 區塊產生 09 系統的海報、橫幅、書籤提示詞。

用法：python3 prompts/tools/gen_prompts.py <輸出資料夾> [key ...]
- 每本書的提示詞寫到 <輸出資料夾>/<key>/poster-1..8.txt、banner-1..6.txt、bookmarks-1..3.txt。
- 學習圖卡：md 第四節有「### 卡 N｜骨架：主題」時，另寫 card-k1..3.txt；每個「- **欄位**」轉成一段，
  「／」換成換行，主圖代號（M1…）對回第二節視覺隱喻庫的畫面描述。第四節只列檔案路徑的書（如 01）略過。
- 舊版單概念三格卡：第四節有「### 概念 N｜舊版：標題（English）」時，每個概念依四種骨架各寫一張 card-1..N.txt；
  可加「- **主圖**：M2」讓圖解用視覺隱喻庫的畫面，三個階段寫成「- 01 關鍵詞｜一行說明」。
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

STYLE = ('【統一風格】純白底 #FFFFFF；所有圖形由粗細一致、互不交叉的純黑細線構成，形體只由線條的錯位、彎折、疏密或斷續浮現，沒有外輪廓線（照構圖裡寫的線條畫法畫）；'
         '唯一重點色 {color}（{cname}），只用在 3 到 5 條關鍵線或一個巨字上，不可加其他顏色或色塊。中文用修長銳利的明體，巨字用極粗黑體；英文用瑞士無襯線體；編號用等寬字。'
         '沒有尖角、鋸齒、實心黑塊、陰影排線、漸層、立體光澤、照片質感、寫實五官。附圖只沿用線條畫法與色彩，不要沿用附圖版面，也不要複製附圖上的任何文字。'
         '畫面只能出現下面【文字】列出的字，逐字照抄；不得印出比例、色碼、版型名稱或任何設計術語。請直接生成圖片。')
def sub(b):
    return len(b['split'][1]) > 6

def big2(b):
    """海報 2：完整書名拆兩行當巨字；書名帶長副題時（悖論、渾沌），只有主書名當巨字，副題改中號粗黑。"""
    s0, s1 = b['split']
    if sub(b):
        return f'巨字「{s0}」拆成兩字分置畫面最上方與最下方、都從畫框邊緣出血；副題「{s1}」以中號粗黑體橫排在主體下方'
    return f'完整書名以巨大的極粗黑體拆成兩行：「{s0}」在畫面最上方、「{s1}」在畫面最下方，都從畫框邊緣出血'

def big3(b):
    """海報 3：完整書名橫跨頂部。"""
    s0, s1 = b['split']
    if sub(b):
        return f'巨大的極粗黑體「{s0}」橫跨畫面頂部、上緣出血，其下一行中號粗黑體副題「{s1}」'
    if len(b['zh']) > 6:
        return f'完整書名以巨大的極粗黑體排兩行橫跨畫面頂部：第一行「{s0}」、第二行「{s1}」，上緣出血'
    return f'完整書名「{b["zh"]}」以巨大的極粗黑體橫跨畫面頂部、上緣出血'

def poster(b, i):
    m = b['motifs'][i % len(b['motifs'])]
    L = [
     f'線場主體（{m}）出血佔約三分之二畫面；巨大的極粗黑體「{b["giant"]}」以實心黑壓在線場上，線條碰到字形時斷開留細白縫，字可被畫框裁掉一小部分；右側 25% 寬、貫穿全高的純白欄（線條在欄邊整齊截止），欄內由上而下：直排明體「{b["zh"]}」、英文「{b["en"]}」、「{b["azh"]}」「{b["aen"]}」、核心提問「{b["q"]}」，欄底等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'主體（{m}）置中、佔畫面中央；{big2(b)}；左側直排小字「{b["azh"]}」，右側水平小字「{b["en"]}」「{b["aen"]}」與「{b["q"]}」，右下角等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'{big3(b)}；主體（{m}）從畫面底部湧起，浪頂線條壓過書名下緣（線條在字邊斷開）；左下白處英文「{b["en"]}」，右下小字「{b["azh"]}」「{b["aen"]}」，中段一句「{b["q"]}」，底部等寬小字「{b["no"]}  STATUS: UNREAD」。',
     f'主體（{m}）偏左下並從左緣出血；數條線的末端旁以極小數字標註 01、02、03、04、05，像放射狀的刻度；右上角直排大號明體書名「{b["zh"]}」（醒目，約佔畫面高度一半）與小字「{b["azh"]}」，右下水平小字「{b["en"]}」「{b["aen"]}」「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'一條寬的線場帶（{m}）從左下角斜向貫穿到右上角，兩側留白；左上留白處水平排大號明體書名「{b["zh"]}」（醒目，字高約畫面寬度的十分之一）與英文「{b["en"]}」，右下留白處水平排「{b["azh"]}」「{b["aen"]}」「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'畫面上半純白、下半是線場（{m}）；巨大的極粗黑體「{b["giant"]}」跨在上下交界，上半在白底、下半壓在線場上（線條斷開留白縫）；上半左側明體「{b["zh"]}」「{b["en"]}」，右上小字「{b["azh"]}」「{b["aen"]}」，底部白邊內「{b["q"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
     f'像一張科學圖表：主體（{m}）佔畫面中央偏右，旁邊有極細黑色引線、虛線點陣與小數字 01、02、03 標註關鍵位置；左上角大號明體書名「{b["zh"]}」（醒目），其下「{b["en"]}」，左下「{b["azh"]}」「{b["aen"]}」「{b["q"]}」，右下等寬「{b["no"]}  STATUS: UNREAD」。',
     f'線場（{m}）佔滿整個畫面；巨大的「{b["giant"]}」兩字是白色負形，黑色線條繞著字形流動把字包出來；底部一條細白帶內水平排「{b["zh"]}」「{b["en"]}」「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」，頂部白邊小字「{b["q"]}」。']
    txt = f'{b["giant"]}、{b["zh"]}、{b["split"][0]}、{b["split"][1]}、{b["en"]}、{b["azh"]}、{b["aen"]}、{b["q"]}、{b["no"]}  STATUS: UNREAD、數字 01–05'
    return f'請生成一張直式單書海報圖片，比例 2:3。\n\n構圖：{L[i]}\n\n【文字】只能出現：{txt}。\n\n' + STYLE.format(**b)
def banner(b, i):
    m = b['motifs'][i % len(b['motifs'])]
    L = [
     f'上方約 60% 是線場（{m}），左右與上緣出血；下方約 40% 純白；完整書名「{b["zh"]}」以巨大的極粗黑體橫排一行，上半壓在線場上、下半落在白帶中；白帶右側「{b["en"]}」「{b["azh"]}」「{b["aen"]}」與等寬「{b["no"]}  STATUS: UNREAD」。',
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
    """把相鄰重複的「X」「X」與 、X、X（或 ：X、X）收成一個。
    例：外國作者不寫中文譯名時 azh == aen；巨字與書名同字（悖論）。"""
    t = re.sub(r'(「[^「」]+」)(\s*)\1', r'\1', t)
    return re.sub(r'([、：])([^、。：]+)、\2(?=[、。])', r'\1\2', t)

SUBJ = {'#FF4F00': '物理', '#2662FE': '數學', '#0FA05C': '心理學', '#D80C65': '哲學'}
CARD_HEAD = ('請直接生成一張直式知識卡圖片（這一行說明不要印在圖上）。\n【整體風格（不可改）】\n'
  '直式 3:4 知識圖卡，純白底 #FFFFFF。整張只用三種顏色：炭墨黑 #171717 的細線與文字、純白、{subj}學科重點色{cname} {color}'
  '（只占畫面約 10%，用在標題關鍵字、編號圓點、主圖中最重要的一條線）。\n'
  '主圖一律用線場畫法：由許多粗細一致、互不交叉的黑色細線構成，物體的形狀只由線條的錯位、轉彎、疏密或斷續浮現出來，沒有外輪廓線，不用陰影、不用漸層、不用灰階填色、不用大塊實心黑。\n'
  '附圖是排版參考（別人的知識卡）：只借它的版面結構，也就是區塊位置、編號方式、引線與資料欄的排法；不要沿用它的顏色、插畫畫風、紙張質感，也不要抄它的任何文字或圖案。不要復古紙張、米黃底色、彩色插畫、照片或寫實素描。\n'
  '每個示意圖都要畫出旁邊文字說的那件東西本身（照各處寫的小圖畫），簡單清楚、像教科書插圖；不要畫和內容無關的裝飾線條。\n'
  '這是一張「文字很多」的知識卡：要有清楚的標題區、多組小標加兩行內文的說明區塊、細引線、編號、底部資料欄。小字要排得整齊，像博物館圖鑑或科學期刊附圖。\n'
  '字體：標題用粗黑體，小標用中黑體，內文用細黑體，全部是繁體中文。下面列出的文字要一字不差照寫，不要自己增加其他中文字；數字與英文可照寫。\n\n')
CARD_LAYOUT = {
  '講原理': '像博物館解剖圖的結構：一個大主體放在畫面中央偏左，左右兩側各三組引線註解，右上角一個小目錄，右下角一個方框插圖，左下角一欄小字資料，底部一條比例尺。',
  '拆步驟': '頂部一條黑底白字的標題橫幅；下方六個編號步驟像階梯一樣由上往下排列、每一階比上一階往右縮排一點，每階左邊是編號、小標與兩行內文，右邊是一張照該步驟畫的示意圖；底部一條提示欄。',
  '分格講解': '文字為主的原理卡：頂部大標題與一行副標；下方是六個編號區塊排成兩欄三列的網格，每個區塊有編號圓點、小標、兩到三行內文，以及一到兩個照該區塊畫的小示意圖；網格下方一條左右對照的比較欄；底部資料欄。沒有大型主圖。',
  '做圖鑑': '頂部標題；中段一個 3 x 2 的標本格，每格有編號、中文名、英文名、一個等高線小圖、兩行說明；下方一條四格的演化序列，以箭頭連接；底部資料欄。'}
CARD_HINT = {
  '引線註解': '（每組：中黑體小標一行，細黑體內文兩行，用細黑線連到主圖，小標前加{cname}編號圓點）',
  '六步驟': '（每步：{cname}編號圓點、中黑體小標、細黑體內文兩行、右邊照括號裡寫的小示意圖）',
  '3 x 2 標本格': '（每格：{cname}編號、中黑體中文名、細英文名、小示意圖、細黑體兩行說明）',
  '編號區塊': '（每塊：{cname}編號圓點、中黑體小標、細黑體內文、括號裡寫的小示意圖）'}

def motif_table(t):
    sec = re.search(r'## 二、視覺隱喻庫.*?(?=\n## )', t, re.S)
    return {m.group(1): (m.group(2).strip(), m.group(3).strip()) for m in
            re.finditer(r'^\| (M\d+) ([^|]+?) \| ([^|]+?) \|', sec.group(0) if sec else '', re.M)}

def item(line):
    """01 標題｜英文｜小圖：…｜第一行，／第二行。 → 多行文字"""
    parts = [x.strip() for x in line.split('｜')]
    head, body = parts[0], parts[-1] if len(parts) > 1 else ''
    extra = [x for x in parts[1:-1] if not x.startswith('小圖')]
    pic = [x for x in parts[1:-1] if x.startswith('小圖')]
    head = '　'.join([head] + extra) + (f'（{pic[0]}）' if pic else '')
    return head + ('\n' + body.replace('／', '\n') if body else '')

def cards(md, b):
    t = open(md, encoding='utf-8').read()
    sec = re.search(r'## 四、學習圖卡內文.*?(?=\n## )', t, re.S)
    if not sec: return []
    mot, out = motif_table(t), []
    for m in re.finditer(r'^### 卡 (\d)｜(講原理|拆步驟|做圖鑑|分格講解)：.*?\n(.*?)(?=^### |\Z)', sec.group(0), re.S | re.M):
        sk, body = m.group(2), m.group(3)
        fields = []
        for line in body.splitlines():
            f = re.match(r'^- \*\*(.+?)\*\*(.*)$', line)
            if f: fields.append([f.group(1), f.group(2), []]); continue
            g = re.match(r'^\s+- (.+)$', line)
            if g and fields: fields[-1][2].append(g.group(1).strip())
        P = [CARD_HEAD.format(subj=SUBJ.get(b['color'], ''), **b), f'【版面】{CARD_LAYOUT[sk]}\n']
        for k, rest, subs in fields:
            note, txt = '', rest
            pm = re.match(r'^（(.+?)）：(.*)$', rest)
            if pm: note, txt = f'（{pm.group(1)}）', pm.group(2)
            else: txt = rest.lstrip('：')
            mm = re.match(r'^(M\d+)\s*\S*?(（[^）]*）|，[^。]*)?。?$', txt.strip())
            if k in ('主圖', '右側大圖') and mm and mm.group(1) in mot:
                name, desc = mot[mm.group(1)]
                txt = f'{name.split()[-1] if " " in name else name}：{desc}。' + ('用細引線對到各步驟。' if k == '右側大圖' else '')
            if k == '右下方框': txt = txt.replace('說明：', '框下兩行小字：')  # 「說明：」會被當成文字印出
            hint = CARD_HINT.get(k, '').format(**b)
            block = f'【{k}】{note}{hint}'
            if txt.strip(): block += ('\n' if note or hint or '／' in txt else '') + txt.strip().replace('／', '\n')
            for sline in subs: block += '\n' + item(sline)
            P.append(block + '\n')
        out.append('\n'.join(P))
    return out

OLD_LAYOUT = [  # 舊版單概念三格卡的四種骨架；{m} 是主圖描述
  '頂部約 15%：粗黑概念標題（水平靠左），下方一行微字英文概念名。中段約 55%：以兩條極細垂直虛線分成三格，同一組線條（{m}）從左貫穿到右並逐格變化，呈現三個階段；3 條重點色線貫穿三格；每格左上角一個巨大粗黑數字 01、02、03。下段約 30%：三欄註解對齊上方三格。',
  '左上角粗黑概念標題與微字英文概念名；畫面中央偏右是一個大的線場圖解（{m}）；三條極細黑色引線從圖解上的三個位置拉到畫面左側的三個標註（大數字＋粗黑關鍵詞＋一行明體說明）。',
  '頂部粗黑概念標題與微字英文概念名；中段是一條由左到右的水平線場帶，像時間軸，線條從左到右逐步變化（{m}）；帶上三個位置各有一個小圓點與大數字 01、02、03；下方對應三個標註（粗黑關鍵詞＋明體說明）。',
  '頂部粗黑概念標題與微字英文概念名；中段一個由同心線構成的大圓環，環內是主圖（{m}），三個階段等距分布在環上，各標大數字 01、02、03 與一條重點色弧線；三個標註水平排在圓環外側（文字一律水平，不沿弧線彎曲）。']

def old_cards(md, b):
    """舊版單概念三格卡：「### 概念 N｜舊版：標題（English）」＋選填「- **主圖**：M2」＋三行「- 01 詞｜說明」。
    每個概念依四種骨架各出一張，檔名 card-1..N。"""
    t = open(md, encoding='utf-8').read()
    sec = re.search(r'## 四、學習圖卡內文.*?(?=\n## )', t, re.S)
    if not sec: return []
    mot, out = motif_table(t), []
    for m in re.finditer(r'^### 概念 \d｜舊版：(.+?)（(.+?)）\s*\n(.*?)(?=^### |\Z)', sec.group(0), re.S | re.M):
        ct, ce, body = m.group(1).strip(), m.group(2).strip(), m.group(3)
        pm = re.search(r'^- \*\*主圖\*\*：(M\d+)', body, re.M)
        desc = mot[pm.group(1)][1] if pm and pm.group(1) in mot else '一組由細線構成、逐步變化的線場'
        desc = desc.replace('橙色', '重點色').replace('藍色', '重點色').replace('綠色', '重點色').replace('洋紅色', '重點色')
        ks = re.findall(r'^- (0\d) (.+?)｜(.+)$', body, re.M)
        k = ''.join(f'{n}：「{w.strip()}」／「{x.strip()}」；' for n, w, x in ks)
        for L in OLD_LAYOUT:
            out.append(f'請生成一張直式概念學習圖卡圖片，比例 3:4。不要放巨大的書名字。\n\n構圖：{L.format(m=desc)}\n'
                       f'概念標題「{ct}」，英文概念名「{ce}」。三個階段：{k}關鍵詞粗黑，說明用明體、字級清楚可讀。'
                       f'底部細線下：左邊小字「{b["zh"]}　{b["azh"]}」，右邊等寬小字「{b["no"]}  STATUS: UNREAD」。\n\n'
                       f'【文字】只能出現以上引號內的字與數字 01、02、03。\n\n' + STYLE.format(**b))
    return out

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
        for i, c in enumerate(cards(md, b)): open(f'{d}/card-k{i+1}.txt', 'w', encoding='utf-8').write(c); n += 1
        for i, c in enumerate(old_cards(md, b)): open(f'{d}/card-{i+1}.txt', 'w', encoding='utf-8').write(dedupe(c)); n += 1
        print(key, 'ok')
    print(n, 'prompts')

if __name__ == '__main__':
    main()
