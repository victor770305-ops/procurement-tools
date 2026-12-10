# 森林場景（初夏・杉林晨霧）畫面效果與程式設定草稿

> 狀態：規劃稿，**還沒改 `index.html`**。使用者已決定森林「不要下雪」，改成**初夏早上約 9 點的日本杉林**：低角度逆光、光束穿過薄霧、青苔與蕨類地面、小徑往深處延伸，左下有一條清澈流動的小溪。
> `index.html` 還在修改中（樹冠擺動 canopy 正在修），行號會變，下面一律用**函式名／變數名**定位。

---

## 0. 邏輯架構（先講清楚再看參數）

森林沿用現有的四層結構，**不新增任何會讓照片變形的位移場**：

| 層 | 現有機制 | 初夏杉林的用法 |
|---|---|---|
| 背景照片 | `FS_S`：平滑深度 `uW` 做視差 warp、DOF、霧、光束、bloom；`uStr` 溪流 | 照片本身不動。「活」靠**光**（霧中光束一開一合、葉面閃光）與**溪水**（沿用櫻花的 `stream` 遮罩） |
| 中景樹枝 | `branch()`＋`branchLayout()`，獨立去背層 `uK` | 換成逆光的青楓（青もみじ）枝，透光的黃綠色，跟深色杉幹對比 |
| 前景垂枝 | `uF`（fg.png） | 上緣兩角：失焦的杉枝＋幾片青楓 |
| 粒子 | `leaves[]`、`dust[]`、`boke[]`，畫在 `FS_L` | 少量杉葉小枝／小枯葉／嫩葉／種子絨毛（新 kind `'forest'`）、光塵（花粉）、光束裡的羽蟲群（新） |

設計原則：
1. **只動獨立圖層、粒子與亮度，不動照片像素位置。** `canopy:0`；杉樹幹又高又直，任何位移場都會讓它彎，最容易被看出來。
2. 飄落物**少而精**：初夏不是落葉季，畫面主角是光與霧。數量約楓葉的一半，但種類多、各有各的落法。
3. 「光塵」與「羽蟲」**只有進到光束裡才亮**（沿用 `FS_L` 裡 `dust` 的 `uDust+ray*4.5`），光束外幾乎看不到，所以畫面不會滿天亂點。
4. 所有新參數都有預設值，楓葉／海邊／櫻花不設定就維持原樣。

---

## 1. `SCENES.forest` 設定草稿

```js
  forest:{ok:false,kind:'forest',leaves:true,branches:'assets/forest/branches.png',label:'初夏・杉林晨霧',hint:'輕點畫面，吹起林間的風',
    /* 飄落物：數量約楓葉的一半；types＝五種東西各自的機率、落速、大小、翻轉（0 綠杉葉小枝 1 枯杉葉小枝 2 小枯葉 3 嫩綠葉 4 種子絨毛）。
       絨毛（float）幾乎不往下掉，在光裡慢慢飄；wat＝溪上同時漂著幾片（桌機、手機）。
       gnats＝光束裡的羽蟲群（群數、每群隻數，各分桌機／手機）。bLow：左下的青楓枝壓低縮小，讓出溪面（同櫻花） */
    bLow:.95,sway:1.1,canopy:0,
    fall:{n:.55,sz:.55,min:2.5,v:.85,spin:1.1,gust:1.6,wat:[4,2],
      types:[{p:.3,v:1.25,s:1,spin:1.4},{p:.25,v:1.25,s:1,spin:1.4},{p:.25,v:.9,s:.9,spin:1},{p:.12,v:.85,s:.85,spin:1.1},
             {p:.08,v:.16,s:.75,spin:.15,flat:.85,float:1,shadow:false}]},
    gnats:{sw:[3,2],n:[10,7]},
    assets:{
      landscape:{color:'assets/forest/scene.jpg',depth:'assets/forest/depth.png',fg:'assets/forest/fg.png',stream:'assets/forest/stream.png',
        focus:.62,light:[.64,.16],glow:[.6,.48],center:[.56,.55],
        haze:.08,fogC:[.92,.95,.88],dof:.3,tw:.7,dust:.18,
        rays:[4.6,.45],rayR:.42,bloom:.42},
      portrait:{color:'assets/forest/scene-portrait.jpg',depth:'assets/forest/depth-portrait.png',fg:'assets/forest/fg-portrait.png',
        focus:.62,light:[.55,.14],glow:[.52,.44],center:[.5,.55],
        haze:.08,fogC:[.92,.95,.88],dof:.3,tw:.7,dust:.18,
        rays:[4.6,.45],rayR:.42,bloom:.42,
        fallback:'landscape',fallbackCenter:[.62,.55]}},   /* 沒有直式圖時用橫式，構圖偏右（小徑＋光），溪流在左邊會被裁掉一部分 */
    card:{to:'致 親愛的你',title:'林子綠了，\n想起你。',msg:'清晨的光穿過薄霧，\n一道一道落進林間，都是想對你說的話。\n願這個夏天，你也被這樣溫柔照著。',from:'— 在晨霧的杉林裡寫給你',seal:'初夏'}}
```

### 1.1 參數理由

| 參數 | 建議值 | 理由 |
|---|---|---|
| `kind` | `'forest'` | `makeAtlas()` 選新的森林圖集；`buildAudio()` 選初夏森林聲音（見 §5 #12） |
| `focus` | `.62` | 對焦在小徑中段、第一排杉樹之後；近處飄落物與遠處林子都有景深 |
| `light` | 橫 `[.64,.16]`／直 `[.55,.14]` | 早上 9 點太陽不高，在林道盡頭上方、樹冠的缺口裡。光束從這裡斜斜往下、往鏡頭方向放射，穿過霧打到小徑與溪面。楓葉是 `[.2,0]`（左上角外），這裡刻意放在畫面內 |
| `glow` | 橫 `[.6,.48]`／直 `[.52,.44]` | 林道盡頭的亮霧；也是 `rayR` 的圓心 |
| `center` | 橫 `[.56,.55]` | 消失點略偏右；左上三分之一留給賀卡文字、左下是溪 |
| `haze` | `.08` | 晨霧是主角之一，比櫻花 `.04` 濃一倍，遠處杉樹一排比一排淡 |
| `fogC` | `[.92,.95,.88]` | 帶一點綠的暖白：晨霧被逆光照亮，又映著滿林的綠。光源附近 `FS_S` 會自動乘 `(.92+.25*exp(-r*2.2))` 變得更亮更暖 |
| `dof` | `.3` | 杉葉細節很碎，DOF 太強會糊成一片 |
| `tw` | `.7` | 葉面閃光：青楓與蕨類是高彩度的綠，現有的 `leafM`（彩度遮罩）可以直接用；比楓葉 1.0 收一點，晨光比午後柔 |
| `dust` | `.18` | 光塵（花粉）平常只有 18% 亮度，進到光束才亮起來（`uDust+ray*4.5`） |
| `rays` | `[4.6,.45]` | 霧中的耶穌光是這個場景最重要的畫面，接近楓葉的預設 `[5,.45]` |
| `rayR` | `.42` | 霧整片偏亮，不限制的話左側的霧也會冒光、跟賀卡文字搶；`.42` 只讓太陽與林道盡頭一帶發光束，範圍比櫻花 `.2` 大 |
| `bloom` | `.42` | 杉林大部分是暗綠色，泛光可以比櫻花 `.25` 多；但霧亮，不能用預設 1 |
| `stream` | `assets/forest/stream.png` | 白＝溪水、水中石頭挖空，跟櫻花相同做法；`FS_S` 的 `uStr` 流動、花瓣漂流邏輯全部沿用 |
| `bLow` | `.95` | 跟櫻花一樣把左下的中景樹枝壓低縮小，讓出溪面 |
| `sway` | `1.1` | 青楓枝細、葉薄，比楓葉預設稍微活潑，但比櫻花 1.6 穩 |
| `canopy` | `0` | **明確關閉**。HANDOFF 記錄使用者反感「整片扯動」，杉樹幹筆直，變形最明顯 |

### 1.2 賀卡文字

| 欄位 | 內容 | 說明 |
|---|---|---|
| `title` | 林子綠了，<br>想起你。 | 與「楓紅了／海風吹來／櫻花開了，想起你。」同一句型 |
| `msg` | 清晨的光穿過薄霧，<br>一道一道落進林間，都是想對你說的話。<br>願這個夏天，你也被這樣溫柔照著。 | 第二行呼應楓葉的「一片一片落下的，都是想對你說的話」，這裡落下的是光；第三行對應楓葉的「願這個季節，你被溫柔包圍」 |
| `from` | — 在晨霧的杉林裡寫給你 | |
| `seal` | 初夏 | 海邊已用「夏海」，森林用「初夏」區分時節 |
| `hint` | 輕點畫面，吹起林間的風 | |

備選標題：「晨霧散開時，\n想起你。」；備選第三行：「天熱了，記得找個有樹蔭的地方休息。」

`msg` 第二行 18 字（楓葉 17 字），直式手機版（`.msg` 16px、`height:min(44dvh,350px)`）要實測會不會多折一行；會的話改成「一道道落進林間，都是想對你說的話。」（17 字）。

### 1.3 配色（CSS，貼在櫻花那組下面）

生圖時要求**左上三分之一是逆光的明亮薄霧**（同櫻花），文字用深苔綠＋白光；印章用深杉綠。

```css
/* 森林（初夏）：左上是逆光的薄霧，文字用深苔綠＋白光；印章是深杉綠 */
body[data-scene=forest] .card{color:#1e3322;text-shadow:0 0 1px rgba(255,255,255,.75),0 0 12px rgba(250,253,244,.82),0 0 30px rgba(246,250,238,.5)}
body[data-scene=forest] .card::before{background:radial-gradient(closest-side,rgba(250,253,244,.36),rgba(246,250,238,.18) 50%,rgba(246,250,238,0))}
body[data-scene=forest] .to,body[data-scene=forest] .from{color:#3a5a3e}
body[data-scene=forest] .card h1{color:#16291a}
body[data-scene=forest] .msg{color:#213a26}
body[data-scene=forest] .rule{background:linear-gradient(rgba(34,70,42,.6),rgba(34,70,42,0));box-shadow:none}
body[data-scene=forest] .seal{background:#2f6a48;color:#f3fbf1;box-shadow:inset 0 0 0 1.5px rgba(225,245,225,.4),0 2px 10px rgba(16,40,22,.3)}
```

**B 案**（成圖左上是暗的杉幹）：不覆寫文字顏色，沿用楓葉的米白字＋暗底，只把暗底換成墨綠：
```css
body[data-scene=forest] .card{text-shadow:0 1px 2px rgba(8,24,12,.6),0 0 18px rgba(8,24,12,.55),0 0 40px rgba(8,24,12,.3)}
body[data-scene=forest] .card::before{background:radial-gradient(closest-side,rgba(10,28,14,.55),rgba(10,28,14,.4) 45%,rgba(10,28,14,.14) 75%,rgba(10,28,14,0))}
body[data-scene=forest] .seal{background:#2f6a48}
```

---

## 2. 飄落物與飄浮物

### 2.1 一覽

| 東西 | 放在哪 | 數量（桌機／手機） | 特色 |
|---|---|---|---|
| 綠杉葉小枝（hue 0） | `leaves[]` | 共約 39／24 片（`n:.55`） | 細長、翻滾著落，落得比葉子快 |
| 枯杉葉小枝（hue 1，紅褐） | 同上 | | 初夏杉樹本來就會落去年的老枝，地上常見紅褐色 |
| 小枯葉（hue 2） | 同上 | | 卵形、帶斑點、邊緣捲 |
| 嫩綠葉（hue 3） | 同上 | | 靠近太陽時第 2 列逆光層會透出黃綠光 |
| 種子絨毛（hue 4） | 同上 | | 幾乎不落，在光裡飄浮；偶爾被上升氣流帶高 |
| 光塵／花粉 | `dust[]`（現有） | 220／120 | 只在光束裡亮；改成約 15% 畫小星芒（格 27） |
| 羽蟲群 | `gnats[]`（新） | 3 群×10／2 群×7 | 在光束裡繞小圈、上下跳動，被點擊吹散後回群 |
| 鏡頭前散景 | `boke[]`（現有） | 11／6 | 不改 |

### 2.2 圖集（`makeAtlas('forest')`）

格位沿用：第 0 列正面、第 1 列背面（偏暗、偏灰）、第 2 列逆光（混入暖白）；格 24 影子、25 光點、26 散景共用，**新增 27 小星芒**（花粉閃光）。

```js
/* 初夏森林的飄落物：0 綠杉葉小枝 1 枯杉葉小枝（紅褐）2 小枯葉 3 嫩綠葉 4 種子絨毛；mode 0 正面、1 背面、2 逆光
   每組顏色：[暗, 中, 亮, 枝／脈] */
const FBIT=[['#2e4a1c','#5c7a2c','#9cb04a','#5a4426'],['#5a2e12','#94521e','#c8843e','#4a2c16'],
            ['#5e3a1a','#9a6630','#cf9c58','#4a2a12'],['#4e6e1a','#8cb032','#cfe070','#6a7a2a']];
function forestBit(g,v,mode){
  const tone=c=>mode===1?mix(c,'#6a6450',.3):mode===2?mix(c,'#f6eab0',.35):c;
  g.lineCap='round';
  if(v===4){   /* 種子絨毛：中心一粒小種子，放射的細絲，絲尾有小絨球 */
    if(mode===2){const q=g.createRadialGradient(0,0,0,0,0,56);q.addColorStop(0,'rgba(255,246,214,.5)');q.addColorStop(1,'rgba(255,240,200,0)');g.fillStyle=q;g.fillRect(-60,-60,120,120)}
    for(let i=0;i<16;i++){const a=i/16*TAU+rand(-.12,.12),l=rand(34,46),x=Math.cos(a)*l,y=Math.sin(a)*l;
      g.strokeStyle=mode===1?'rgba(225,225,215,.55)':'rgba(255,253,244,.8)';g.lineWidth=1.6;g.beginPath();g.moveTo(0,0);g.lineTo(x,y);g.stroke();
      g.fillStyle='rgba(255,252,240,.55)';g.beginPath();g.arc(x,y,2.6,0,TAU);g.fill()}
    g.fillStyle=tone('#7a5a32');g.beginPath();g.ellipse(0,0,3,6,0,0,TAU);g.fill();return}
  const[c0,c1,c2,st]=FBIT[v].map(tone);
  if(v<=1){   /* 杉葉小枝：彎曲細枝，兩側交錯的短錐形針葉；再分出兩根小側枝 */
    const twig=(x0,y0,ang,len,w)=>{const x1=x0+Math.sin(ang)*len,y1=y0-Math.cos(ang)*len;
      g.strokeStyle=st;g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x0+Math.sin(ang+.25)*len*.5,y0-Math.cos(ang+.25)*len*.5,x1,y1);g.stroke();
      for(let t=.08,j=0;t<1;t+=.07,j++){const x=x0+(x1-x0)*t,y=y0+(y1-y0)*t,s=j%2?1:-1;
        for(const k of[0,1]){const a=ang+s*(.7+k*.25),l=rand(7,11)*(1-t*.35);
          g.strokeStyle=k?c2:(t<.5?c0:c1);g.lineWidth=3;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.sin(a)*l,y-Math.cos(a)*l);g.stroke()}}};
    twig(0,46,-.1,92,2.6);twig(-2,10,-.75,34,1.8);twig(1,-14,.6,28,1.6);return}
  /* 葉片（2 枯葉、3 嫩葉）：卵形、尖端朝上、主脈與側脈；枯葉多幾個斑點、邊緣較暗像捲起來 */
  const path=()=>{g.beginPath();g.moveTo(0,-50);g.bezierCurveTo(26,-34,28,18,0,46);g.bezierCurveTo(-28,18,-26,-34,0,-50);g.closePath()};
  path();const q=g.createLinearGradient(-26,0,26,0);q.addColorStop(0,c0);q.addColorStop(.5,c2);q.addColorStop(1,c1);g.fillStyle=q;g.fill();
  g.save();path();g.clip();
  if(v===2)for(let i=0;i<5;i++){g.fillStyle=rgba(st,.25);g.beginPath();g.arc(rand(-14,14),rand(-30,30),rand(1.5,4),0,TAU);g.fill()}
  g.strokeStyle=rgba(st,.5);g.lineWidth=1;
  for(let y=-36;y<=36;y+=9)for(const s of[-1,1]){g.beginPath();g.moveTo(0,y);g.quadraticCurveTo(s*10,y-8,s*22,y-14);g.stroke()}
  g.restore();
  g.strokeStyle=st;g.lineWidth=2;g.beginPath();g.moveTo(0,-46);g.lineTo(0,52);g.stroke();   /* 主脈＋葉柄 */
  path();g.lineWidth=v===2?3:1.4;g.strokeStyle=rgba(st,v===2?.6:.35);g.stroke()}
```

`makeAtlas()` 的分支（放在 `kind==='sakura'` 那行旁邊）與新增格 27：

```js
if(kind==='forest')[0,1,2,3,4].forEach(i=>[0,1,2].forEach(m=>{g.save();g.translate(i*128+64,m*128+64);g.rotate(rand(-.3,.3));forestBit(g,i,m);g.restore()}));
/* …原本的 24 影子、25 光點、26 散景… */
if(kind==='forest'){g.save();g.translate(448,3*128+64);   /* 27：花粉的小星芒（暖白，十字長芒＋亮核） */
  for(const[a,l,w]of[[0,46,2.6],[Math.PI/2,46,2.6],[Math.PI/4,22,1.8],[-Math.PI/4,22,1.8]]){g.save();g.rotate(a);const q=g.createLinearGradient(0,-l,0,l);
    q.addColorStop(0,'rgba(255,236,190,0)');q.addColorStop(.5,'rgba(255,250,228,.9)');q.addColorStop(1,'rgba(255,236,190,0)');g.fillStyle=q;g.fillRect(-w/2,-l,w,2*l);g.restore()}
  const q=g.createRadialGradient(0,0,0,0,0,16);q.addColorStop(0,'rgba(255,252,236,1)');q.addColorStop(1,'rgba(255,230,180,0)');g.fillStyle=q;g.fillRect(-16,-16,32,32);g.restore()}
```

> 杉葉的針葉線寬 3px（128px 格），畫到螢幕 10–25px 時靠 mipmap 縮小，會變成帶點顆粒的細長剪影，剛好像杉葉。如果太細看不見，把針葉線寬加到 4。

### 2.3 大小、落速、翻轉（對應 `newLeaf()`／`step()` 現有公式）

現有公式：
- 大小 `lerp(5,50,d^1.5)*rand(.8,1.2)*螢幕係數*sz+min`
- 落速 `vyT=(22+16*(1-flat))*fall*sc*(.75+.25|sin ph|)`、橫向 `vxT=(wind+sin*26*amp)*sc`、`sc=(.25+.9d)*螢幕係數`

整體 `sz:.55,min:2.5`，再乘各型的 `s`：

| 型 | `p` | 遠 d=.1 | 中 d=.5 | 近 d=.85 | `v`（再乘整體 `.85`） | `spin` | 落法 |
|---|---|---|---|---|---|---|---|
| 0 綠杉葉 | .30 | 5 px | 11.6 px | 24.5 px | 1.25 → 約 1.06 | 1.4 | 細長，翻滾快，落得最快 |
| 1 枯杉葉 | .25 | 同上 | | | 同上 | 1.4 | 同上 |
| 2 小枯葉 | .25 | 4.8 | 10.7 | 22.3 | .9 → .77 | 1.0 | 像楓葉一樣左右擺盪 |
| 3 嫩綠葉 | .12 | 4.6 | 10.3 | 21 | .85 → .72 | 1.1 | 輕，擺盪大 |
| 4 絨毛 | .08 | 4.4 | 8.8 | 17 | 特殊（見下） | .15 | 漂浮，不翻面（`flat:.85`） |

**絨毛（`float:1`）的特殊運動**（`step()` 落下中的分支裡）：
```js
if(T.float){const up=Math.sin(time*.23+L.ph)*Math.sin(time*.11+L.ph*2);   /* 偶爾一陣上升氣流 */
  vyT=(5+3*Math.sin(L.ph*.5)-up*9)*sc;vxT=(wind*1.3+Math.cos(L.ph)*14)*sc}
```
- 不畫影子（`shadow:false`），落地後停 10–20 秒才淡出（比葉子短）。
- 翻轉：`buildQuads()` 裡 `Math.max(.1,|cos|)` 改成 `Math.max(T.flat??.1,…)`，最多壓扁到 85%。

`newLeaf()` 依 `types[].p` 抽 hue（不再是平均的 `Math.floor(Math.random()*5)`），並把該型的 `v/s/spin` 乘進 `fall/size/wrx/wry`；沒有 `types` 的季節維持原本的抽法。

### 2.4 落地、溪上漂流

- 落地後照楓葉邏輯停在青苔上 28–50 秒再淡出，有淡淡的影子（格 24）。
- 落在溪面（`STR>.6`）就順流漂走，碰到岸邊沿岸滑——**完全沿用櫻花的 `L.wat` 邏輯**。
- 溪上補充：現有程式寫死 `nw<(W<720?5:9)`；森林飄落物少，改成讀 `F.wat`（`[4,2]`），沒設時維持 `[9,5]`。
- **順帶發現的既有小 bug**：落地那一行 `if(L.wat){L.hold=rand(14,24);L.svx=0}` 之後又寫了 `L.hold=rand(28,50)`，所以溪上的花瓣停留時間其實是 28–50 秒，`14–24` 沒生效。改這行時一起修（把 `L.hold=rand(28,50)` 移到 `if(L.wat)` 前面）。

### 2.5 遠近景深模糊、遮擋

沿用 `buildQuads()` 的 `bias=clamp((|d-focus|-.15)*7*(.4+dof*.6),0,3.6)`（mip bias 模糊）：`focus:.62、dof:.3` 時遠景（d≈.1）bias≈1.5、中景清楚、`d>.95` 的貼鏡頭葉子 `dep=-1` 不被遮擋、半透明。
飄落物在杉樹幹後面時由 `FS_L` 的 `occ` 自動遮住，不用改。

### 2.6 光塵（花粉）

`dust[]` 不改數量與運動（現有的布朗運動＋微微上飄 `-2.2`，正好像晨光裡上升的塵）。只改兩點：
- `buildQuads()` 畫 dust 時：`kind==='forest'&&m.ph>5.3`（約 16%）改用格 27 小星芒，大小 `r*.8`。
- 亮度靠 `dust:.18`：光束外很淡，光束內最多亮到 1.8 倍，像花粉一粒粒被光照亮。

### 2.7 光束裡的羽蟲群（新）

初夏早晨的林間，光束裡常有一小團羽蟲上下飛舞；逆光時才看得到。每隻就是一個很小的光點（格 25），**用 dust 的畫法**（`fl=-2`，加法混合、亮度 `uDust+ray*4.5`），所以只有在光束裡會發亮，跑出光束就淡掉——不需要在 CPU 端判斷光束位置。

```js
let gnats=[];
/* 羽蟲群：群中心避開左上的賀卡與左下的溪；每隻繞著中心快速繞小圈、上下跳動 */
function gnatReset(){gnats=[];const G=SCENES[SC].gnats;if(!G||RM)return;const sm=W<720?1:0;
  for(let s=0;s<G.sw[sm];s++){const cx=rand(.42,.92)*W,cy=rand(.25,.6)*H,d=rand(.45,.8);
    for(let i=0;i<G.n[sm];i++)gnats.push({cx,cy,d,ox:0,oy:0,vx:0,vy:0,ph:rand(0,TAU),f1:rand(1.6,3.2),f2:rand(2.4,4.8),R:rand(10,26),bob:rand(6,14),x:cx,y:cy})}}
function gnatStep(dt){for(const g of gnats){
  g.cx+=wind*.04*dt;if(g.cx>W*1.1)g.cx-=W*1.2;if(g.cx<-W*.1)g.cx+=W*1.2;   /* 整群跟著風慢慢偏 */
  g.ox+=g.vx*dt;g.oy+=g.vy*dt;g.vx*=Math.exp(-dt*1.6);g.vy*=Math.exp(-dt*1.6);g.ox*=Math.exp(-dt*.5);g.oy*=Math.exp(-dt*.5);   /* 被吹散後慢慢回群 */
  const t=time+g.ph;g.x=g.cx+g.ox+Math.sin(t*g.f1)*g.R+Math.sin(t*g.f2*1.7)*g.R*.35;g.y=g.cy+g.oy+Math.sin(t*g.f2)*g.bob+Math.sin(t*.9)*g.bob*1.5}}
/* buildQuads() 內（dust 之後）： */
for(const g of gnats){const s=shift(g.d,g.x,g.y),r=lerp(2.2,4.5,g.d)*s[2],a=.5*(.7+.3*Math.sin(time*23+g.ph));   /* 翅膀反光，快速閃爍 */
  quad(g.x+s[0],g.y+s[1],r,0,0,r,25,a,-2,clamp((Math.abs(g.d-PL.focus)-.12)*5,0,2.5),g.d)}
```
- 呼叫時機：`boot()` 與 `setScene()` 在建好 `dust`／換完場景後 `gnatReset()`；`resize` 時也重設（中心是螢幕座標）；`step()` 結尾 `gnatStep(dt)`。
- 群中心固定在螢幕座標、深度 `.45–.8`，畫的時候套 `shift()`，所以會跟著視差移動，跟背景樹幹的相對位置一致。

---

## 3. 光與氛圍

### 3.1 霧中光束
- `light` 放在畫面內樹冠缺口的太陽位置，`FS_R` 從每個像素往太陽方向累加透光遮罩，杉樹幹擋住的地方自然形成一道道暗縫——這是杉林最好看的畫面。
- `rays:[4.6,.45]`、`rayR:.42`。光束顏色不改（`vec3(1.,.82,.55)` 暖金），早晨的光本來就偏暖。
- **光縫隨風一開一合**：`FS_R` 的 `msk()` 已經用 `uWP`（風的相位）推動雜訊貼圖，起風時光縫會閃動，不用改。
- **光束隨霧呼吸**（可選，JS 端，不改 shader）：`render()` 傳 `uRK` 時乘 `1+.18*Math.sin(time*.07)*Math.sin(time*.031+2)`，霧變濃變淡的感覺，週期約 1–2 分鐘。

### 3.2 霧
- `haze:.08`、`fogC:[.92,.95,.88]`：遠處的杉樹一排比一排淡，帶一點綠。
- `FS_S` 現有的流動薄霧帶（`band`，深度 `.02–.8` 之間）會在林道中段慢慢流動，正好是晨霧；靠近光源的霧自動較亮。

### 3.3 bloom 與葉面閃光
- `bloom:.42`：太陽、霧最亮處、溪面反光會泛光；杉林暗部不受影響。
- `tw:.7`：青楓、蕨類的高光處，葉片翻動時一閃一閃（現有 `leafM` 彩度遮罩，只作用在畫面上半到中段）。這是「樹在動」的主要感受來源——**只改亮度，不動像素**。
- 溪面：`uStr` 已有的細碎反光（`sg`），光束打到溪上時會更亮，不用改。

### 3.4 前景、中景的光
- 中景青楓（`uK`）在 `FS_S` 裡乘 `br` 並混 3% 暖色（現有），逆光的黃綠葉會隨亮度呼吸一起起伏。
- 生圖時要求青楓枝「backlit, translucent yellow-green」，讓樹枝層本身就是發亮的；不要在程式裡另外加光。

---

## 4. 點擊互動：林間吹起一陣風（不扭照片）

`gust(x,y)` 現有行為保留（推開飄落中的葉子、從上方補一批、捲起地上的、推動光塵），森林再加：

1. **從樹冠落下一些東西**：現有的補充量 `rand(6,10)*gust`，`gust:1.6` → 10–16 片（依 `types` 的比例，多半是杉葉小枝與枯葉）。
2. **光塵被攪動**：現有 `dust` 的推力已含切向分量（`dx/d*.7-dy/d*.5`），會打旋；不用改。
3. **羽蟲群散開再聚回**：半徑 `R=.35*max(W,H)` 內，`g.vx+=dx/d*f*260; g.vy+=dy/d*f*180-f*60`（`f=(1-d/R)^2`），之後由 `gnatStep()` 的回群力慢慢拉回，約 3–4 秒。
4. **絨毛被吹高**：`float` 型在半徑內的，額外 `L.vy-=f*80`，看起來像被風捲起來飄。
5. **樹枝**：只有中景青楓層（`uK`）與前景層（`uF`）會因為 `BR` 的彈簧擺動，而且照 `zoneBends()` 的延遲，風從點擊處一叢一叢吹過去。它們是**獨立的去背圖層**，擺動不會拉扯背景照片。
6. **可選：點溪面泛起漣漪**：海邊的水圈（`uRing`）目前只在 `uHasM`（海的水域遮罩）裡作用。要在溪上用，得在 `FS_S` 把水圈迴圈搬到溪流區塊之後，改乘 `max(wa,stm)`，`gust()` 裡 `if(STR&&STR[dIdx(x,y)]>.6)addRing(x,y,.6)`。風險中等（動到海邊共用的程式），建議第二階段再做。

**明確不做**：
- 不開 `canopy`、不在 `FS_S` 加任何依點擊位置的位移（例如以點擊點為中心的扭曲波）。
- 不用點擊去推 `uOff`／`uZ`（那會讓整張照片跟著晃）。

---

## 5. 要改 `index.html` 的地方

### 5.1 清單

| # | 位置 | 改法 | 風險 |
|---|---|---|---|
| 1 | `SCENES` | 加 `forest`（§1） | 低。`probeScenes()` 只在 `assets/forest/scene.jpg` 存在時開放按鈕 |
| 2 | `<style>` 櫻花那組之後 | 加 `body[data-scene=forest]` 配色（§1.3） | 低 |
| 3 | `veil` 文字（`/sakura/.test(...)` 下一行） | `if(/forest/.test(location.hash+location.search))…textContent='晨霧正在散開…';` | 低 |
| 4 | 選單版本 `V1.5.1` | 改 `V1.6.0 · 作者 Victor`；完成後更新 `HANDOFF.md` | 低 |
| 5 | `makeAtlas()`＋新函式 `forestBit()` | §2.2：`kind==='forest'` 分支、新增格 27 | 低。只有森林會走到 |
| 6 | `newLeaf()` | 依 `F.types` 抽 hue，乘上該型的 `v/s/spin`；記下 `L.ty` | 中。所有季節共用，**沒有 `types` 時結果要跟現在一模一樣** |
| 7 | `step()` 落葉迴圈 | 絨毛的漂浮運動、`shadow:false` 型落地停 10–20 秒；溪上補充改讀 `F.wat`；修 `L.wat` 的 hold 被覆蓋 | 中 |
| 8 | `buildQuads()` | `flat` 夾住壓扁量；`shadow:false` 型跳過影子；dust 16% 用格 27；畫 `gnats` | 中 |
| 9 | 新增 `gnats`、`gnatReset()`、`gnatStep()` | §2.7；`boot()`、`setScene()`、`resize` 時重設 | 低 |
| 10 | `gust()` | 羽蟲散開、絨毛吹高（§4） | 低 |
| 11 | `render()` | 可選：`uRK` 乘呼吸係數（§3.1） | 低 |
| 12 | `buildAudio()` | `kind==='forest'` 目前會落到**楓葉的聲音（有秋天的蟲鳴）**。建議沿用 `sakuraAudio()` 的架構（輕風＋溪水聲 `brook`＋鳥），把鳥換成初夏林間的：大瑠璃、黃眉姬鶲、樹鶯（初夏仍在唱）、遠處的杜鵑（ホトトギス）、小啄木鳥敲擊聲；不要蟲鳴 | 中（建議另開一個工作） |
| 13 | `boot()` 的 `window.__card` | 加 `get gnats(){return gnats}`、`get nv(){return nv}` 方便測試 | 低 |
| 14 | 素材 | `assets/forest/`：`scene.jpg`、`depth.png`、`stream.png`、`fg.png`、`branches.png`（青楓枝 A 根在右、B 根在左，同櫻花拼法）、直式 `scene-portrait.jpg`／`depth-portrait.png`／`fg-portrait.png`。另寫 `FOREST-GPT-TASK.md` 再去網頁版 ChatGPT 生圖（生圖前先告知使用者） | 高，見下 |

不需要改：`FS_S` 主 shader、`FS_R` 光束、`FS_L`、`usePlates()`、`MAXQ`。總 quad 數估計：飄落物 39×最多 3（影子＋本體＋逆光）＋地上最多 150＋光塵 220＋散景 11＋羽蟲 30 ≈ 530，遠低於上限 1500。

### 5.2 風險重點

1. **深度圖（最高風險）**：杉樹幹細長、針葉細節碎。照 HANDOFF 的教訓，**不能直接用 GPT 深度圖**：先大幅模糊（約 24–28px）當遠近底，再把杉樹幹整塊當近景（可改寫 `tools/fixdepth-sakura.py`），並疊邊緣檢查對齊。樹幹的深度若比彩圖寬或窄，視差時邊緣會出現光暈或被撕開。溪面深度要是平滑漸層（溪水沿深度方向流動，深度有雜訊水就會亂流）。
2. **溪流遮罩**：跟櫻花一樣，白＝水面、水中石頭挖空；遮罩邊緣若蓋到青苔，青苔會跟著流動。生成後疊在主圖上檢查。
3. **畫面太暗或太亮**：杉林容易整片暗綠。生圖要求「明亮的晨霧＋清楚的光束＋深色杉幹」，光束與飄落物的對比才出得來；左上要留亮霧放文字。
4. **光束蓋到賀卡文字**：`light` 在右上，光束往左下放射會經過文字區。`rayR:.42` 是先估的，圖到了以後若光束蓋到文字，縮小 `rayR` 或把 `light` 往右移。
5. **`newLeaf()` 共用**：改完要確認楓葉、櫻花的葉子數量、大小、落速不變（`types` 不存在時走原本的路）。
6. **canopy 程式正在修**：森林設 `canopy:0`，`FS_S` 裡 `if(uCan>0.)` 不會進去，兩邊互不影響；合併時注意不要覆蓋到對方的修改。

### 5.3 測試方法

**開啟**：本機預覽網址加 `?s=forest&debug`（或 `?debug#forest`；`__card` 只在網址有 `?debug` 時才有）。DevTools 裝置模式切 **1280×800** 與 **375×812** 各測一次（`W<720` 會走手機數量）。

**主控台快轉**（預覽窗不在畫面上時動畫會被降速，所以用 `step` 快轉）：
```js
for(let i=0;i<250;i++)__card.step(1/25);__card.render();     // 快轉 10 秒
__card.leaves.length                                          // 桌機約 39＋地上的；手機約 24＋地上的
__card.leaves.filter(l=>l.wat).length                         // 溪上約 4（手機 2）
__card.gnats.length                                           // 桌機 30、手機 14、減少動態時 0
__card.nv                                                     // 約 500 上下，< 9000（MAXQ*6）
__card.PL.str                                                 // true：溪流有載入
__card.gust(innerWidth*.6,innerHeight*.4);for(let i=0;i<25;i++)__card.step(1/25);
__card.gnats.map(g=>Math.hypot(g.ox,g.oy)|0)                  // 點擊後羽蟲有被吹開；再快轉 5 秒應回到接近 0
for(let i=0;i<3000;i++)__card.step(1/25);__card.leaves.length // 跑 2 分鐘：數量穩定，沒有越積越多
```

**目視檢查（兩種尺寸都做）**：
- [ ] 滑鼠移到四個角落（手機用傾斜）：**杉樹幹保持筆直**，不彎、不液化；邊緣沒有撕裂或光暈。截兩端的圖疊起來比對樹幹。
- [ ] 連點 10 次：只有飄落物、光塵、羽蟲、樹枝層、前景層在動，照片本身沒有任何一塊被扯動。
- [ ] 溪水往下游流、石頭不動、青苔不跟著流；落到溪上的杉葉順流漂走。
- [ ] 光束從右上的太陽往左下放射，杉幹之間有暗縫；起風時光縫閃動；光束沒有蓋住賀卡文字。
- [ ] 光塵與羽蟲：光束外幾乎看不到，進到光束才亮；羽蟲群不會出現在賀卡文字上。
- [ ] 飄落物經過樹幹後方時被遮住；五種東西都看得到（絨毛較少，要多看一會）；嫩綠葉靠近太陽時透出黃綠光。
- [ ] 整體不過曝；霧有層次。
- [ ] 賀卡文字在橫式左上、直式下方都清楚；第二行在手機上沒有多折行。
- [ ] 季節來回切換：楓葉 → 森林 → 櫻花 → 森林。圖集正確重建（`atlasK`），楓葉上沒有羽蟲（`gnatReset()` 有清空）。
- [ ] DevTools → Rendering → `prefers-reduced-motion: reduce`：飄落物變少變慢、沒有羽蟲。
- [ ] 效能：Performance 錄 10 秒，桌機穩定 60fps；手機模式 CPU 4× 降速時不低於 40fps。
