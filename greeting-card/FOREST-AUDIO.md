# 森林場景聲音規劃：初夏・晨霧杉林

> **場景**：初夏早上約 9 點的日本杉林。低角度逆光，光束穿過薄霧；地面是青苔與蕨類，小徑往深處延伸，左下有一條清澈流動的小溪。
> **做法**：全部用 WebAudio 程式合成，不用任何錄音。本檔只是規劃與草稿，還沒有改 `index.html`。

---

## 0. 先說邏輯架構

1. **底層（一直都在）**
   - 極輕的林間風，比照櫻花：`wk:.1`、`lpk:.75`。
   - 左下的溪流聲：沿用櫻花 `brook` 的做法，但這條溪在畫面裡比較大、比較近，所以水聲**略大一點、比較寬**，氣泡有時連成一串（潺潺），偶爾有一聲水滴落在石頭上。
2. **鳴唱層（一直有鳥在唱）**
   - 兩隻「固定位置的歌手」：大琉璃（オオルリ）站在一側樹梢，黃眉黃鶲（キビタキ）站在另一側。
   - 各自唱一陣（30–80 秒，每句間隔 3.5–9 秒）、歇一陣（15–45 秒），彼此錯開。所以幾乎隨時都有一隻在唱，偶爾兩隻疊在一起。
   - 這就是初夏森林「早晨合唱」的骨架。
3. **事件層（一陣一陣，分遠近）**
   - **近層**：其他鳥每 4–10 秒來一段，35% 機率被另一隻接唱或疊上。有黑臉鵐（アオジ）、日本山雀、鷦鷯（只在溪邊，偏左）、灰鶺鴒（沿著溪飛過）、紫綬帶（サンコウチョウ「月日星，ホイホイホイ」）、小星頭啄木鳥。
   - **遠層**：每 8–20 秒一段，都比較悶、殘響多。有小杜鵑「特許許可局」、北方中杜鵑「ポポ、ポポ」、大杜鵑「カッコウ」、遠處的樹鶯、啄木鳥連打或綠啄木鳥「ピョー」。
   - **遠處的春蟬**（エゾハルゼミ「ミョーキン、ミョーキン、ケケケ」）：每 35–70 秒，2–3 隻一起叫一小段。
   - **河鹿蛙**（カジカガエル「フィ、フィ、フィ…ヒュルルル」）：只有溪流開著時才叫，每 25–50 秒一次，偏左。
   - **晨露滴落**：霧氣在杉葉上凝成水滴，每 10–25 秒滴下一兩滴，落在蕨葉上。
4. **互動層**
   - 點畫面時，`gust()` 讓風變大（現有機制）。
   - 新增 `AU.poke()`：被吹動的杉枝灑下 3–7 滴晨露；30% 機率驚起一隻小鳥；附近正在唱的歌手停 3–6 秒。
5. **導演規則**（照使用者過去的回饋）
   - 風很小、持續。
   - 鳥要多種類，每次唱法不同，會接唱重疊，分遠近兩層。
   - 溪是真的「流水聲」，只有畫面有溪流（`PL.str`）時才淡入。

### 刻意不放或壓低的聲音

| 項目 | 處理 | 原因 |
|---|---|---|
| 合成的葉片「沙沙」聲 | 不放 | 以前試過，聽起來像雜訊或流水，已經被否決（`rust=[]`）。 |
| 白天的蟬群（油蟬、小蟬等） | 不放 | 太吵。只用遠處、零星的春蟬，它正好是初夏杉林與山毛櫸林的蟬。 |
| 雨蛙、森樹蛙的大合唱 | 不放 | 太密。只用溪邊單隻的河鹿蛙，而且很稀疏。 |
| 腳步聲 | 不放 | 觀看者沒有在走路。 |
| 第二層溪水嘶聲（1.3 kHz） | 預設很小聲 | 如果聽起來像「嘶——」就整個拿掉（程式裡有標示）。 |

---

## 1. 聲景組成與音量層次

主音量 `master` 是 0.16。下表是每種聲音單獨出現時的短時 RMS 目標（dBFS）。風的數字是我用 Node 模擬「棕噪音＋biquad 低通」算出來的；其他是依濾波器與匯流排增益推算的估計值，**都要用 §4 的量測腳本校正**。

| 層 | 聲音 | 出現方式 | 目標短時 RMS | 聲像 | 對照櫻花 |
|---|---|---|---|---|---|
| 底 | 林間風 | 一直都在，跟著風的呼吸與點擊起伏 | 約 **−67.5**（一般）、**−63.6**（陣風最大） | 立體棕噪音 | 與櫻花相同 |
| 底 | 溪流 | 畫面有溪時淡入 | 底噪約 −65.5；氣泡的瞬間峰值低於 −52 | 主體 −0.55，氣泡散在 −0.85 ～ −0.25 | 櫻花溪水約 −67（森林大 1–2 dB） |
| 鳴唱 | 大琉璃、黃眉黃鶲 | 兩隻輪流或重疊，一直有歌聲 | −47 ～ −50 | 各在一側 ±0.25 ～ 0.7 | 櫻花近處的鳥約 −46 |
| 近 | 黑臉鵐、山雀、鷦鷯、鶺鴒、紫綬帶、小啄木鳥 | 每 4–10 秒一段，35% 接唱 | −47 ～ −51（鷦鷯壓到 0.55 倍） | ±0.65；鷦鷯與鶺鴒在溪邊（左） | 相近 |
| 遠 | 杜鵑類、遠處的樹鶯、啄木鳥 | 每 8–20 秒一段 | 乾聲 −57 ～ −60，加殘響後約 −54 ～ −57 | ±0.85 | 櫻花的遠層（雲雀、山斑鳩）相近 |
| 遠 | 春蟬 | 每 35–70 秒，4–10 秒長 | 約 −60 | ±0.85，2–3 隻散開 | 新增 |
| 中 | 河鹿蛙 | 每 25–50 秒（溪開著時） | −52 ～ −55 | −0.75 ～ −0.4 | 新增 |
| 近 | 晨露滴落 | 每 10–25 秒一兩滴 | 瞬間約 −56，平均 RMS 可忽略 | 隨機 | 新增 |
| 互動 | 點擊晨露＋驚鳥 | 一次 3–7 滴；0.9 秒內只觸發一次 | 和自然滴落相同 | 跟著點擊的 x 位置 | 新增 |

整體驗收標準：熱鬧程度和櫻花差不多，整體中位數在櫻花 ±1.5 dB 以內，峰值不高於櫻花。詳見 §4。

---

## 2. 合成方法與 `forestAudio()` 草稿

### 接進 `buildAudio` 的位置

- 在 `if(kind==='beach')return beachAudio();` 的下一行加上 `if(kind==='forest')return forestAudio();`，`function forestAudio(){…}` 放在 `beachAudio()` 定義的後面。
- `forestAudio` 只用到開頭就宣告好的共用工具：`A, R, rr, buf, master, verb, wind, lp, wg, rust, panTo`，加上全域的 `clamp`。
- 它**不使用** `birdBus`、`farBus`、`tone`、`trill`。這些是用 `const` 宣告在後面的，提早 return 時還在暫時性死區（TDZ），一碰就會報錯。所以森林自己建三條匯流排。
- `tv()` 原本寫在 `sakuraAudio()` 裡面，下面先複製一份。之後可以把 `tv` 搬到 `buildAudio` 開頭（`panTo` 的下面）給兩個場景共用。

### 2.1 匯流排

| 匯流排 | 低通 | dry | wet（送進共用的 `verb`） | 用途 |
|---|---|---|---|---|
| `NB`（近處的鳥、河鹿蛙） | 6800 Hz | 0.55 | 0.5 | 和櫻花的 birdBus 一樣。高大的杉樹幹之間有明顯的回聲 |
| `FB`（遠處） | 4000 Hz | 0.28 | 0.9 | 和櫻花的 fbus 一樣，悶、殘響多；霧天的遠處更悶 |
| `SB`（晨露、翅膀） | 6000 Hz | 0.8 | 0.25 | 近、乾 |

### 2.2 各種聲音的做法

| 聲音 | 做法 |
|---|---|
| 林間風 | 沿用共用的 `wind`，設 `wk:.1, lpk:.75`（與櫻花相同），起始值 `wg=.015`、`lp=200`。 |
| 溪流 | 底噪：白噪音經帶通 620 Hz、Q 0.7，增益 0.02（櫻花是 650 Hz／0.018），聲像 −0.55。<br>第二層「流速起伏」：帶通 1.3 kHz、Q 1.4，增益 0.004，加 0.17 Hz 的 LFO 讓它 ±0.003 起伏，聲像 −0.3。<br>氣泡：450–1600 Hz 往上滑 1.6–2.6 倍，15–50 ms，每 0.025–0.1 秒一顆，每顆的聲像在 −0.85 ～ −0.25 之間散開，所以溪是「一片」而不是一點。<br>12% 機率連成 3–5 顆的「咕嚕」串（間隔 18 ms、音越來越高）；4% 機率是 1.8–2.6 kHz、60 ms 的「叮」（水滴落在石頭上）。 |
| 大琉璃 `oruri`（歌手） | 每句 3–6 個清亮口哨音，2.2–4.2 kHz，每個 0.1–0.26 秒，可能是上揚、下滑或快速重複「リリリ」，每句都不同。60% 的句子以沙啞的「ジジッ」收尾：2.6–3.2 kHz，`vib:350, vf:70`。 |
| 黃眉黃鶲 `kibitaki`（歌手） | 三種句型：「ピッポ、ピッポ」（高低兩音成對）、「ピッコロロ」（一個高音加 5–8 個下滑小顫音）、類似「オーシーツクツク」的口哨＋兩個短高音。 |
| 黑臉鵐 `aoji` | 「チョッ、チー、チリリ」：2–4 段，從短下滑音（4.2→3.2 kHz）、細長高音（4.8–6 kHz）、4–6 個快速小顫音中隨機組合；一次唱 2–3 句，句間 1.5–3 秒。 |
| 日本山雀 `shiju` | 「ツツピー」或「ツピー」：高音 4.7–5.4 kHz，低音 3.5–3.9 kHz，重複 3–6 次。 |
| 鷦鷯 `misosazai` | 溪邊，3.5–6 秒的高速長歌：3–7 kHz 的顫音串與單音交錯，每秒約 30 個音。這種鳥本來很大聲，所以振幅壓到 0.55 倍；聲像固定在 −0.8 ～ −0.4。 |
| 灰鶺鴒 `kisekirei` | 沿著溪飛過時的「チチン」：5.2–6.2 kHz 的兩個短音，2–4 組，聲像一組一組往同一個方向移動。 |
| 紫綬帶 `sankou` | 「ツキヒー」三個沙啞音（2.6–3.4 kHz，`vib:250`），接 3–5 聲「ホイ」（1.9–2.25 kHz 的圓潤口哨）。 |
| 小星頭啄木鳥 `kogera` | 60% 是「ギー」（3.2–3.45 kHz，`vib:420`）；40% 是在附近輕敲樹皮。 |
| 小杜鵑 `hototogisu`（遠） | 「キョッキョ、キョキョキョ」：5 個 1.7–2.3 kHz、0.09–0.16 秒的銳利音，重複 1–3 次。 |
| 北方中杜鵑 `tsutsudori`（遠） | 「ポポ、ポポ」：500 Hz 左右的低沉雙音，每秒一組，4–8 組。 |
| 大杜鵑 `kakkou`（遠） | 「カッ・コウ」：720→690 Hz，接 580→545 Hz，3–6 次。 |
| 遠處的樹鶯 `uguisuFar` | 簡化版的櫻花 uguisu（長口哨加句尾），走遠層，唱 2–3 句。 |
| 啄木鳥 `woodpecker`（遠） | 每一下敲擊 `knock` 是帶通噪音（敲擊音高的 2.2 倍、Q 2.5、16 ms），加一個 420–620 Hz、45 ms 內衰減的正弦。<br>55% 是連打「ドロロロッ」：11–18 下，間隔 48–58 ms，越打越輕，其中 45% 會隔 2.5–5 秒再打一次；45% 是綠啄木鳥「ピョー、ピョー」（1.7→1.25 kHz 下滑，3–6 聲）。<br>同一隻鳥會在同一個位置出現 2–4 次。 |
| 春蟬 `cicadas`（遠） | 正弦載波經 90–120 Hz 方波振幅調變（蟬的脈衝質感）。「ミョー」是 2.7→3.4 kHz、0.34 秒，「キン」是 3.7 kHz、0.16 秒，重複 3–6 次後接 6–11 個「ケケケ」短脈衝。2–3 隻錯開 0–2.5 秒、散在不同位置。 |
| 河鹿蛙 `kajika` | 4–8 聲越來越高、越來越快的純口哨「フィ、フィ…」（1.4→2.3 kHz）；70% 以一聲帶顫音的長音「ヒュルルル」收尾（`vib:220, vf:22–30`）。 |
| 晨露 `drip` | 正弦 1.3–2.6 kHz，35–60 ms 內往上滑 1.5–2.2 倍並衰減（水滴的「嘀」），加一個 8 ms、高通 4 kHz 的噪音（打在蕨葉上的細「嗒」）。 |
| 驚飛的翅膀 `flutter` | 帶通 600–850 Hz 的噪音，用 14–20 Hz 的 LFO 做振幅調變，0.35–0.6 秒，聲像往外側飄走。 |

### 2.3 程式草稿（接近可直接貼上）

```js
  /* ---------- 初夏・晨霧杉林：極輕的林間風＋左下的溪流＋早晨的鳥（大琉璃、黃眉黃鶲輪唱；黑臉鵐、鷦鷯等近處的鳥；遠處杜鵑、啄木鳥、春蟬）＋溪邊的河鹿蛙＋杉葉晨露 ---------- */
  function forestAudio(){
    wg.gain.value=.015;lp.frequency.value=200;
    const filt=(type,f,q=.7)=>{const x=A.createBiquadFilter();x.type=type;x.frequency.value=f;x.Q.value=q;return x};
    const pn=p=>clamp(p,-.9,.9);
    const mk=(f,dry,wet)=>{const b=A.createGain(),l=filt('lowpass',f,1),d=A.createGain(),w=A.createGain();d.gain.value=dry;w.gain.value=wet;b.connect(l);l.connect(d).connect(master);l.connect(w).connect(verb);return b};
    const NB=mk(6800,.55,.5),   /* 近處的鳥、河鹿蛙 */
          FB=mk(4000,.28,.9),   /* 遠處：悶、殘響多 */
          SB=mk(6000,.8,.25);   /* 晨露、翅膀：近、乾 */
    const noise=buf(3,1,d=>{for(let k=0;k<d.length;k++)d[k]=R()*2-1});
    /* 一個音（同櫻花的 tv） */
    function tv(t,dur,curve,amp,pan,bus,o={}){const os=A.createOscillator(),g=A.createGain(),o2=A.createOscillator(),g2=A.createGain();
      os.frequency.setValueCurveAtTime(Float32Array.from(curve),t,dur);o2.frequency.setValueCurveAtTime(Float32Array.from(curve,f=>f*2),t,dur);g2.gain.value=o.h2??.08;
      if(o.vib){const l=A.createOscillator(),lg=A.createGain(),lg2=A.createGain();l.frequency.value=o.vf||30;lg.gain.value=o.vib;lg2.gain.value=o.vib*2;l.connect(lg).connect(os.frequency);l.connect(lg2).connect(o2.frequency);l.start(t);l.stop(t+dur+.03)}
      const at=o.at??Math.min(.02,dur*.2);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(amp,t+at);g.gain.setValueAtTime(amp,t+dur*(o.hold??.6));g.gain.linearRampToValueAtTime(0,t+dur);
      os.connect(g);o2.connect(g2).connect(g);panTo(g,pan,bus);os.start(t);o2.start(t);os.stop(t+dur+.03);o2.stop(t+dur+.03)}
    /* 一小段濾波噪音 */
    function nz(t,dur,type,f,q,amp,pan,bus,o={}){const s=A.createBufferSource(),x=filt(type,f,q),g=A.createGain();s.buffer=noise;
      const at=o.at??.004;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(amp,t+at);g.gain.exponentialRampToValueAtTime(.0001,t+dur);
      s.connect(x).connect(g);panTo(g,pan,bus);s.start(t,rr(.1,2.3));s.stop(t+dur+.02)}
    /* 振幅調變音（蟬） */
    function amTone(t,d,curve,a,p,bus,rate){const o=A.createOscillator(),am=A.createGain(),l=A.createOscillator(),lg=A.createGain(),g=A.createGain();
      o.frequency.setValueCurveAtTime(Float32Array.from(curve),t,d);l.type='square';l.frequency.value=rate;lg.gain.value=.5;am.gain.value=.5;l.connect(lg).connect(am.gain);
      g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+Math.min(.04,d*.3));g.gain.setValueAtTime(a,t+d*.7);g.gain.linearRampToValueAtTime(0,t+d);
      o.connect(am).connect(g);panTo(g,p,bus);o.start(t);l.start(t);o.stop(t+d+.02);l.stop(t+d+.02)}
    /* 同一隻鳥連唱幾句 */
    const rep=(fn,t,a,p,n,g0,g1)=>{let x=0;for(let i=0;i<n;i++){x+=fn(t+x,a*(i?rr(.8,1):1),p);if(i<n-1)x+=rr(g0,g1)}return x};

    /* ===== 兩隻歌手 ===== */
    /* 大琉璃：清亮的口哨句，每句不同，常以沙啞的「ジジッ」收尾 */
    function oruri(t,a,p){const k=rr(.95,1.05);let x=0;const n=3+(R()*4|0);
      for(let i=0;i<n;i++){const v=R(),f=rr(2200,4200)*k;let d=rr(.1,.26);
        if(v<.45)tv(t+x,d,[f,f*rr(1.1,1.35),f*rr(.95,1.15)],a*rr(.7,1),p,NB,{h2:.05});         /* 上揚 */
        else if(v<.75)tv(t+x,d,[f*1.2,f,f*.8],a*rr(.7,1),p,NB,{h2:.05});                        /* 下滑 */
        else{const m=2+(R()*3|0);for(let q=0;q<m;q++)tv(t+x+q*.07,.055,[f,f*1.15],a*.7,p,NB,{h2:.05});d=m*.07}   /* 「リリリ」 */
        x+=d+rr(.03,.09)}
      if(R()<.6){const fz=rr(2600,3200)*k;tv(t+x+.05,.09,[fz,fz*.95],a*.55,p,NB,{vib:350,vf:70,h2:.25});tv(t+x+.17,.09,[fz,fz*.95],a*.5,p,NB,{vib:350,vf:70,h2:.25});x+=.3}
      return x}
    /* 黃眉黃鶲：「ピッポ、ピッポ」／「ピッコロロ」／口哨＋兩個短高音 */
    function kibitaki(t,a,p){const k=rr(.95,1.05),v=R();let x=0;
      if(v<.45){const n=3+(R()*3|0);for(let i=0;i<n;i++){tv(t+x,.08,[3200,3900].map(f=>f*k),a*.8,p,NB);tv(t+x+.1,.1,[2600,2400].map(f=>f*k),a*.75,p,NB);x+=.26}}
      else if(v<.8){tv(t,.09,[3600,4200].map(f=>f*k),a*.8,p,NB);x=.12;const m=5+(R()*4|0),f=rr(2800,3300)*k;
        for(let q=0;q<m;q++)tv(t+x+q*.045,.04,[f*1.1,f*.9],a*.6*(1-q*.06),p,NB,{h2:.08});x+=m*.045}
      else{const n=2+(R()*2|0);for(let i=0;i<n;i++){tv(t+x,.14,[2400,2900,2700].map(f=>f*k),a*.7,p,NB,{h2:.06});
        tv(t+x+.17,.07,[4200,3800].map(f=>f*k),a*.6,p,NB);tv(t+x+.27,.07,[4200,3800].map(f=>f*k),a*.55,p,NB);x+=.42}}
      return x}
    const side=R()<.5?-1:1;
    const singers=[{fn:oruri,amp:.075,pan:side*rr(.3,.7),next:A.currentTime+rr(1,4),bout:rr(30,80)},
                   {fn:kibitaki,amp:.065,pan:-side*rr(.25,.6),next:A.currentTime+rr(6,14),bout:rr(30,80)}];
    function sing(until){for(const v of singers)while(v.next<until){
      if(v.bout<=0){v.next+=rr(15,45);v.bout=rr(30,80);if(R()<.4)v.pan=pn(Math.sign(v.pan)*rr(.25,.7));continue}   /* 歇一陣，有時換一根樹枝 */
      const d=v.fn(v.next,v.amp*rr(.85,1),v.pan),st=d+rr(3.5,9);v.next+=st;v.bout-=st}}

    /* ===== 近處的鳥 ===== */
    function aoji1(t,a,p){const k=rr(.95,1.05);let x=0;const parts=2+(R()*3|0);
      for(let i=0;i<parts;i++){const v=R();
        if(v<.35){tv(t+x,.045,[4200,3200].map(f=>f*k),a*.6,p,NB,{h2:.1});x+=.09}                       /* 「チョッ」 */
        else if(v<.65){const f=rr(4800,6000)*k;tv(t+x,rr(.12,.2),[f,f*1.02],a*.55,p,NB,{h2:.04});x+=.24}  /* 「チー」 */
        else{const m=4+(R()*3|0),f=rr(3400,4500)*k;for(let q=0;q<m;q++)tv(t+x+q*.04,.032,[f,f*.85],a*.55,p,NB,{h2:.08});x+=m*.04+.06}}   /* 「チリリ」 */
      return x}
    const aoji=(t,a,p)=>rep(aoji1,t,a,p,2+(R()*2|0),1.5,3);
    function shiju(t,a,p){let x=0;const n=3+(R()*4|0),hi=rr(4700,5400),lo=rr(3500,3900),three=R()<.4;
      for(let i=0;i<n;i++){if(three){tv(t+x,.055,[hi,hi*1.03],a*.45,p,NB);x+=.085}tv(t+x,.07,[hi,hi*1.04],a*.55,p,NB);tv(t+x+.1,.14,[lo,lo*.95],a*.65,p,NB,{hold:.4});x+=rr(.34,.44)}
      return x}
    function misosazai(t,a){const p=rr(-.8,-.4);let x=0;const L=rr(3.5,6);a*=.55;   /* 溪邊；這種鳥本來很大聲，要壓 */
      while(x<L){if(R()<.5){const m=5+(R()*8|0),f=rr(4000,7000);for(let q=0;q<m;q++)tv(t+x+q*.03,.024,[f,f*rr(.8,1.2)],a*rr(.7,1),p,NB,{h2:.05});x+=m*.03}
        else{const f=rr(3000,6500),d=rr(.04,.08);tv(t+x,d,[f,f*rr(.7,1.3)],a*rr(.8,1),p,NB,{h2:.05});x+=d}
        x+=rr(.005,.03)}return x}
    function kisekirei(t,a){let x=0;const n=2+(R()*3|0),dir=R()<.5?-1:1,p0=rr(-.85,-.3);   /* 沿著溪飛過 */
      for(let i=0;i<n;i++){const pp=pn(p0+dir*i*.12),f=rr(5200,6200);tv(t+x,.04,[f,f*1.1],a*.5,pp,NB,{h2:.05});tv(t+x+.07,.05,[f*1.05,f*.95],a*.55,pp,NB,{h2:.05});x+=rr(.35,.6)}
      return x}
    function sankou(t,a,p){const k=rr(.95,1.05);
      tv(t,.1,[3000,2600].map(f=>f*k),a*.5,p,NB,{vib:250,vf:60,h2:.2});tv(t+.13,.1,[2900,3300].map(f=>f*k),a*.55,p,NB,{vib:250,vf:60,h2:.2});
      tv(t+.27,.22,[3400,3200].map(f=>f*k),a*.6,p,NB,{vib:200,vf:60,h2:.2});   /* 「ツキヒー」 */
      let x=.6;const n=3+(R()*3|0);for(let i=0;i<n;i++){tv(t+x,.16,[1900,2250,2150].map(f=>f*k),a*.8,p,NB,{h2:.05,at:.03});x+=rr(.24,.3)}   /* 「ホイホイホイ」 */
      return x}
    function kogera(t,a,p){let x=0;const k=rr(.95,1.05);
      if(R()<.6){const n=1+(R()*2|0);for(let i=0;i<n;i++){tv(t+x,rr(.28,.38),[3200,3450,3300,3100].map(f=>f*k),a*.4,p,NB,{vib:420,vf:rr(60,75),h2:.2});x+=rr(.5,.8)}}
      else{const n=4+(R()*5|0);for(let i=0;i<n;i++){knock(t+x,rr(700,800),a*.35,p,NB);x+=rr(.12,.35)}}
      return x}

    /* ===== 遠處 ===== */
    function hototogisu(t,a,p){const k=rr(.94,1.06),n=1+(R()*3|0);let x=0;
      for(let i=0;i<n;i++){let y=0;for(const[d,f1,f2]of[[.16,1700,2300],[.09,2100,1900],[.09,2200,1900],[.1,2300,2000],[.16,2200,1700]]){tv(t+x+y,d,[f1*k,f2*k],a,p,FB,{h2:.12,at:.012});y+=d+.035}
        x+=y+(i<n-1?rr(1.2,2.2):0)}return x}
    function tsutsudori(t,a,p){const k=rr(.94,1.06),n=4+(R()*5|0);let x=0;
      for(let i=0;i<n;i++){tv(t+x,.13,[520,500].map(f=>f*k),a,p,FB,{h2:.25,at:.03});tv(t+x+.25,.15,[520,490].map(f=>f*k),a,p,FB,{h2:.25,at:.03});x+=rr(.85,1)}return x}
    function kakkou(t,a,p){const k=rr(.95,1.05),n=3+(R()*4|0);let x=0;
      for(let i=0;i<n;i++){tv(t+x,.2,[720,690].map(f=>f*k),a,p,FB,{h2:.2,at:.02});tv(t+x+.3,.32,[580,545].map(f=>f*k),a*.9,p,FB,{h2:.2,at:.03});x+=rr(.9,1.1)}return x}
    function uguisu1(t,a,p){const k=rr(.93,1.07),L=rr(.9,1.4);tv(t,L,[1050,1110,1170,1205,1225,1235].map(f=>f*k),a*.8,p,FB,{vib:7,vf:6,h2:.1});let x=L+rr(.12,.22);
      tv(t+x,.1,[1700,2200,2450].map(f=>f*k),a*.85,p,FB);x+=.14;tv(t+x,rr(.3,.42),[2700,3250,3150,2800,2350].map(f=>f*k*rr(.97,1.03)),a,p,FB);return x+.42}
    const uguisuFar=(t,a,p)=>rep(uguisu1,t,a,p,2+(R()*2|0),3,6);
    function knock(t,f,a,p,bus){nz(t,.016,'bandpass',f*2.2,2.5,a*5,p,bus,{at:.001});
      const o=A.createOscillator(),g=A.createGain();o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*.7,t+.03);
      g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+.002);g.gain.exponentialRampToValueAtTime(.0001,t+.045);o.connect(g);panTo(g,p,bus);o.start(t);o.stop(t+.06)}
    const wp={pan:rr(-.85,.85),f:rr(420,620),n:2+(R()*3|0)};   /* 同一隻啄木鳥固定在同一個位置 */
    function woodpecker(t,a){if(wp.n--<=0){wp.pan=rr(-.85,.85);wp.f=rr(420,620);wp.n=2+(R()*3|0)}const p=wp.pan;let x=0;
      const roll=(m,g)=>{let iv=rr(.048,.058);for(let i=0;i<m;i++){knock(t+x,wp.f*rr(.98,1.02),a*g*(1-i/m*.55),p,FB);x+=iv;iv*=1.012}};
      if(R()<.55){roll(11+(R()*8|0),1);if(R()<.45){x+=rr(2.5,5);roll(9+(R()*8|0),.85)}}                     /* 「ドロロロッ」 */
      else{const n=3+(R()*4|0);for(let i=0;i<n;i++){tv(t+x,.32,[1700,1500,1250],a*1.6,p,FB,{h2:.1,at:.03});x+=rr(.4,.5)}}   /* 綠啄木鳥「ピョー、ピョー」 */
      return x}
    const FAR=[['hototogisu',.22,hototogisu],['tsutsudori',.18,tsutsudori],['kakkou',.1,kakkou],['uguisuFar',.25,uguisuFar],['woodpecker',.25,null]];
    /* 春蟬「ミョーキン、ミョーキン、ケケケ」：2–3 隻在遠處錯開叫 */
    function harusemi(t,a,p){const k=rr(.95,1.05),r=rr(90,120),n=3+(R()*4|0);let x=0;
      for(let i=0;i<n;i++){amTone(t+x,.34,[2700,3300,3400].map(f=>f*k),a*.8,p,FB,r);amTone(t+x+.38,.16,[3700*k,3600*k],a,p,FB,r);x+=rr(.62,.75)}
      const m=6+(R()*6|0);for(let q=0;q<m;q++)amTone(t+x+q*.075,.045,[4100*k,3900*k],a*.7,p,FB,r);return x+m*.075}
    function cicadas(t,a){const n=2+(R()*2|0);let x=0;for(let i=0;i<n;i++){const st=i*rr(0,2.5);x=Math.max(x,st+harusemi(t+st,a*rr(.6,1),rr(-.85,.85)))}return x}
    /* 河鹿蛙「フィ、フィ、フィ…ヒュルルル」：溪邊 */
    function kajika(t,a){const p=rr(-.75,-.4),n=4+(R()*5|0),k=rr(.95,1.05);let x=0,sp=rr(.3,.4);
      for(let i=0;i<n;i++){const f=(1400+i/n*900)*k;tv(t+x,.1,[f*.95,f,f*1.02],a*(.6+.4*i/n),p,NB,{h2:.04,at:.02});x+=sp;sp=Math.max(.14,sp*.85)}
      if(R()<.7){const f=2300*k;tv(t+x,rr(.6,1),[f,f*1.04,f*.98],a*.9,p,NB,{h2:.04,vib:220,vf:rr(22,30)});x+=1}
      return x}

    /* ===== 晨露、翅膀 ===== */
    function drip(t,p,a=1){const o=A.createOscillator(),g=A.createGain(),f=rr(1300,2600),d=rr(.035,.06);
      o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*rr(1.5,2.2),t+d);
      g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.018*a,t+.003);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);panTo(g,p,SB);o.start(t);o.stop(t+d+.01);
      nz(t+d*.6,.008,'highpass',4000,.7,.03*a,p,SB,{at:.001})}   /* 打在蕨葉上的細「嗒」 */
    function flutter(t,p){const d=rr(.35,.6),s=A.createBufferSource(),bp=filt('bandpass',rr(600,850),.8),am=A.createGain(),l=A.createOscillator(),lg=A.createGain(),env=A.createGain();
      s.buffer=noise;am.gain.value=.5;l.frequency.value=rr(14,20);lg.gain.value=.5;l.connect(lg).connect(am.gain);
      env.gain.setValueAtTime(0,t);env.gain.linearRampToValueAtTime(.12,t+.03);env.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(bp).connect(am).connect(env);
      if(A.createStereoPanner){const q=A.createStereoPanner();q.pan.setValueAtTime(p,t);q.pan.linearRampToValueAtTime(pn(p+(p<0?-.4:.4)),t+d);env.connect(q).connect(SB)}else env.connect(SB);
      s.start(t,rr(.1,2.2));l.start(t);s.stop(t+d+.02);l.stop(t+d+.02)}

    /* ===== 溪流（左下）：只有畫面有溪流時才開（音量由 audioTick 依 PL.str 淡入淡出） ===== */
    const brook=A.createGain();brook.gain.value=0;brook.connect(master);
    const wn=A.createBufferSource();wn.buffer=buf(6,1,d=>{for(let k=0;k<d.length;k++)d[k]=R()*2-1});wn.loop=true;
    {const b1=filt('bandpass',620,.7),g1=A.createGain();g1.gain.value=.02;wn.connect(b1).connect(g1);panTo(g1,-.55,brook);   /* 主水聲 */
     const b2=filt('bandpass',1300,1.4),g2=A.createGain(),lf=A.createOscillator(),lg=A.createGain();g2.gain.value=.004;lf.frequency.value=.17;lg.gain.value=.003;lf.connect(lg).connect(g2.gain);lf.start();
     wn.connect(b2).connect(g2);panTo(g2,-.3,brook)}   /* 流速起伏；聽起來像嘶聲就整段拿掉 */
    function bubble(t,f=rr(450,1600),d=rr(.015,.05),a=rr(.003,.012),p=rr(-.85,-.25),up=rr(1.6,2.6)){const o=A.createOscillator(),g=A.createGain();
      o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*up,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+d);
      o.connect(g);panTo(g,p,brook);o.start(t);o.stop(t+d+.01)}
    function water(t){const r=R(),p=rr(-.85,-.25);
      if(r<.12){const n=3+(R()*3|0),f=rr(400,800);for(let i=0;i<n;i++)bubble(t+i*.018,f*(1+i*.18),rr(.015,.03),rr(.003,.008),p)}   /* 「咕嚕」一串 */
      else if(r<.16)bubble(t,rr(1800,2600),.06,.008,p,rr(1.1,1.3));                                               /* 「叮」水滴落在石頭上 */
      else bubble(t)}

    /* ===== 導演 ===== */
    const NEAR=[['aoji',.2,aoji],['shiju',.17,shiju],['misosazai',.13,misosazai],['kogera',.12,kogera],['kisekirei',.12,kisekirei],['sankou',.1,sankou]];
    const wpick=(T,avoid=[])=>{for(;;){let r=R()*T.reduce((s,q)=>s+q[1],0),e;for(e of T){r-=e[1];if(r<=0)break}if(!avoid.includes(e[0]))return e}};
    const T0=A.currentTime;
    let nextAt=T0+rr(3,6),farAt=T0+rr(5,10),cicAt=T0+rr(15,35),frogAt=T0+rr(10,25),dripAt=T0+rr(6,14),bubAt=T0,pokeT=-9;const lastK=[];
    function sched(until){sing(until);
      const on=brook.gain.value>.01;
      if(on)while(bubAt<until){water(bubAt);bubAt+=rr(.025,.1)}else bubAt=until;
      while(frogAt<until){frogAt+=(on?kajika(frogAt,rr(.04,.05)):0)+rr(25,50)}
      while(dripAt<until){const p=rr(-.8,.8);drip(dripAt,p,rr(.5,1));if(R()<.4)drip(dripAt+rr(.2,.9),pn(p+rr(-.2,.2)),rr(.4,.8));dripAt+=rr(10,25)}
      while(cicAt<until)cicAt+=cicadas(cicAt,rr(.022,.03))+rr(35,70);
      while(farAt<until){const e=wpick(FAR),p=rr(-.85,.85);
        farAt+=(e[0]==='woodpecker'?woodpecker(farAt,rr(.035,.05)):e[2](farAt,rr(.04,.055),p))+rr(8,20)}
      while(nextAt<until){const e=wpick(NEAR,lastK),k=e[0];lastK.unshift(k);lastK.length=2;
        const p=rr(-.65,.65),a=rr(.06,.085);let x=e[2](nextAt,a,p);
        if(R()<.35){const e2=wpick(NEAR,[k]),st=nextAt+x*rr(.3,.8);   /* 另一隻接唱，常常疊在一起 */
          x=Math.max(x,st-nextAt+e2[2](st,a*rr(.6,.85),pn(-p+rr(-.2,.2))))}
        nextAt+=x+rr(4,10)}}
    /* 點擊：被吹動的杉枝灑下晨露；偶爾驚起一隻小鳥；附近正在唱的鳥停一下 */
    function poke(xn){const t=A.currentTime;if(t-pokeT<.9)return;pokeT=t;const p=pn(xn*2-1),n=3+(R()*5|0);
      for(let i=0;i<n;i++)drip(t+rr(.3,1.6),pn(p+rr(-.35,.35)),rr(.5,1));
      if(R()<.3){flutter(t+rr(.15,.35),pn(p+rr(-.2,.2)));tv(t+rr(.1,.3),.06,[5600,6200,5800],.035,p,NB,{h2:.05})}
      for(const v of singers)if(Math.abs(v.pan-p)<.5)v.next=Math.max(v.next,t+rr(3,6));
      dripAt=Math.max(dripAt,t+rr(6,10))}
    wn.start();wind.start();
    return{A,master,lp,wg,wk:.1,lpk:.75,rust,sched,brook,poke,bus:{near:NB,far:FB,fx:SB,brook},
      skip:t=>{if(nextAt<t)nextAt=t+rr(2,4);if(farAt<t)farAt=t+rr(4,10);if(cicAt<t)cicAt=t+rr(10,30);if(frogAt<t)frogAt=t+rr(8,20);if(dripAt<t)dripAt=t+rr(4,10);if(bubAt<t)bubAt=t;
        for(const v of singers)if(v.next<t)v.next=t+rr(.5,4)},
      stop:()=>{try{wind.stop();wn.stop()}catch(e){}}}}
```

### 2.4 不單調的做法

- **種類**：
  - 歌手 2 種，輪流唱或重疊。
  - 近層 6 種：黑臉鵐、山雀、鷦鷯、灰鶺鴒、紫綬帶、小啄木鳥。
  - 遠層 5 種：小杜鵑、北方中杜鵑、大杜鵑、樹鶯、啄木鳥（連打或綠啄木鳥的叫聲）。
  - 再加上春蟬、河鹿蛙、晨露。
  - `lastK` 保證連續 3 段的近層鳥不會是同一種。
- **每次唱法不同**：
  - 大琉璃每句的音數、上揚或下滑、有沒有「ジジッ」都是隨機的。
  - 黃眉黃鶲有 3 種句型，黑臉鵐每句的組合都不同。
  - 所有的鳥都有音高係數（±5%）與句數的隨機。
- **接唱與重疊**：
  - 兩隻歌手各自排程，會自然疊到。
  - 近層有 35% 的段落會被接唱，接唱從前一段的 30–80% 處開始。
  - 春蟬 2–3 隻錯開叫。
- **遠近兩層**：
  - 近層走 `NB`（6.8 kHz）。
  - 遠層走 `FB`（4 kHz，殘響 0.9）。
  - 溪邊的鳥與蛙固定在左側，跟畫面的溪對得上。
- **空間的連續性**：
  - 歌手站在固定的樹枝上，偶爾才換位置。
  - 啄木鳥在同一個位置出現 2–4 次。
  - 灰鶺鴒沿著溪的方向飛過。

### 2.5 大約 90 秒會聽到什麼（示意）

```
0s   風＋溪（一直都在，溪在左）
2s   大琉璃（右上樹梢）「ピーリー、ポイヒー…ジジッ」
8s   黑臉鵐「チョッ、チー、チリリ」── 10s 山雀從左邊接「ツツピー」
11s  大琉璃又一句（唱法不同）
14s  遠處小杜鵑「キョッキョ、キョキョキョ」
16s  晨露滴一滴
20s  黃眉黃鶲（左）「ピッコロロ」，和大琉璃疊在一起
26s  鷦鷯在溪邊一長串快歌（左、壓低）
31s  遠處北方中杜鵑「ポポ、ポポ、ポポ」
38s  遠處春蟬兩三隻「ミョーキン、ミョーキン…ケケケ」
45s  灰鶺鴒沿溪飛過「チチン、チチン」
52s  河鹿蛙「フィ、フィ、フィ…ヒュルルル」（左）
58s  遠處啄木鳥「ドロロロッ」
66s  紫綬帶「ツキヒー、ホイホイホイ」
75s  大琉璃歇唱，只剩黃眉黃鶲和溪
85s  遠處樹鶯「ホーホケキョ」兩句
```

---

## 3. 與點擊互動的連動

1. **風**：不用改。`gust()` 會加大 `gustV`，`audioTick` 依 `ws` 拉高 `wg` 與 `lp`，風「呼」一下再退回去。森林用 `wk:.1`，和櫻花一樣輕（陣風最大約 −63.6 dBFS）。
2. **灑下晨露**：在 `gust(x,y)` 裡（`hideHint()` 的下一行）加：
   ```js
   if(AU&&soundOn&&AU.poke)AU.poke(x/W,y/H);
   ```
   - 聲像依點擊的水平位置決定。點擊後 0.3–1.6 秒內滴下 3–7 滴，和畫面上樹枝約 0.4 秒漸強的擺動（`BR.wf`）對得上。
   - 0.9 秒內連點只算一次，狂點也不會變吵。
3. **驚鳥**：有 30% 機率出現翅膀撲動加一聲短促的「ヒッ」，聲像往外側飄。
4. **歌手停一下**：點擊位置左右 0.5 以內的歌手會停 3–6 秒才再唱，像被風驚到；之後自然恢復。
5. **自然滴落讓位**：點完之後 6–10 秒內不會有自然的晨露。
6. **畫面配合（可選）**：如果有霧粒或光塵粒子，點擊時讓附近粒子被吹散（現有 `gust()` 已經會推 `dust`），聲音與畫面就會同步。
7. **提示文字**建議：`hint:'輕點畫面，搖落杉葉上的晨露'`。

### 整合清單

- `SCENES.forest` 加 `kind:'forest'`（與圖組一起）。
- `buildAudio` 加分支（見 §2 開頭）。
- `gust()` 加 `AU.poke` 那一行。
- 放溪流遮罩 `assets/forest/stream.png`（白＝水面），`PL.str` 為真時，`audioTick` 已經會自動淡入 `AU.brook`。
  - 直式圖如果沒有溪：溪水、河鹿蛙、鷦鷯會自動變少（鷦鷯仍會出現，只是偏左；若想更嚴格，可在 `sched` 裡讓鷦鷯只在 `on` 時被選）。
- 依使用者規則，改程式時要遞增畫面上的版本號（V1.x.x），並標示作者 Victor。

---

## 4. 用 OfflineAudioContext 驗證音量

做法：用離線 context 跑 `buildAudio`，每 0.15 秒用 `suspend()` 模擬一次 `audioTick`（風的呼吸、`sched`），然後算整段 RMS、每秒 RMS 的分位數與峰值。**和櫻花在同一支腳本裡一起量**，看相對差距（兩個場景都有溪，比較時兩邊都開溪）。

在 `index.html?debug` 的主控台貼上（需要先接好 `forestAudio`；`__card.buildAudio` 是現成的除錯入口）：

```js
async function measureAudio(kind,{sec=90,wind=true,events=true,brook=false,solo=null,pokes=[]}={}){
  const sr=44100,A=new OfflineAudioContext(2,Math.round(sr*sec),sr),au=__card.buildAudio(A,kind);
  au.master.gain.value=.16;
  if(au.brook)au.brook.gain.value=brook?1:0;
  if(!events)au.sched=()=>{};   /* 只剩風（brook:true 時再加溪的底噪）；櫻花的遠處蟲鳴與溪的氣泡也在 sched 裡，一併關掉 */
  if(solo&&au.bus)for(const[k,g]of Object.entries(au.bus))if(k!==solo)g.gain.value=0;   /* 只聽某一條匯流排 */
  const wk=wind?(au.wk??1):0,lpk=au.lpk??1;if(!wind)au.wg.gain.value=0;
  const tick=t=>{const ws=clamp(Math.abs(7+5*Math.sin(t*.13)+3*Math.sin(t*.41+1.3))/45,0,1),br=.5+.5*Math.sin(t*.23)*Math.sin(t*.071);
    au.wg.gain.setTargetAtTime((.13+.12*br+.12*ws)*wk,t,.8);au.lp.frequency.setTargetAtTime((190+130*br+200*ws)*lpk,t,.8);
    if(au.poke&&pokes.some(p=>p>=t-.075&&p<t+.075))au.poke(Math.random());
    au.sched(t+1.5)};
  tick(0);
  for(let i=1;i*.15<sec-.2;i++)A.suspend(i*.15).then(()=>{tick(A.currentTime);A.resume()});
  const b=await A.startRendering(),L=b.getChannelData(0),Rc=b.getChannelData(1),per=[];let peak=0,all=0;
  for(let s=2;s<Math.floor(sec);s++){let q=0;for(let i=s*sr;i<(s+1)*sr;i++){const l=L[i],r=Rc[i];q+=l*l+r*r;const m=Math.max(Math.abs(l),Math.abs(r));if(m>peak)peak=m}per.push(Math.sqrt(q/(2*sr)));all+=q}
  const dB=v=>+(20*Math.log10(v||1e-9)).toFixed(1),S=[...per].sort((a,b)=>a-b),pc=p=>dB(S[Math.min(S.length-1,Math.floor(p*S.length))]);
  return{kind,rms:dB(Math.sqrt(all/(2*sr*per.length))),p10:pc(.1),median:pc(.5),p90:pc(.9),max:pc(1),peak:dB(peak),
    busy:+(100*per.filter(v=>dB(v)>-45).length/per.length).toFixed(1)}}   /* busy＝超過 −45 dBFS 的秒數 % */

/* 比較：每種跑 3 次取平均（亂數不固定） */
const rows=[];for(const k of['sakura','forest'])for(let r=0;r<3;r++){
  rows.push({...await measureAudio(k,{events:false,sec:30}),test:'風單獨'});
  rows.push({...await measureAudio(k,{events:false,brook:true,sec:30}),test:'風＋溪底噪'});
  rows.push({...await measureAudio(k,{sec:120,brook:true}),test:'整體（有溪）'});
  rows.push({...await measureAudio(k,{sec:120}),test:'整體（無溪，直式）'});}
rows.push({...await measureAudio('forest',{sec:120,brook:true,pokes:[10,25,40,55,70,85,100]}),test:'森林＋點擊'});
for(const s of['near','far','fx'])rows.push({...await measureAudio('forest',{sec:120,wind:false,solo:s}),test:'單軌 '+s});
console.table(rows);
```

注意：
- `suspend()` 一定要在 `startRendering()` 之前全部排好；0.15 秒的間隔不會落在同一個 128 frame 的區塊。
- 「風＋溪底噪」把 `sched` 關掉了，所以只量到溪的底噪、沒有氣泡；氣泡的貢獻要從「整體（有溪）」看。

### 驗收標準（森林 vs 櫻花，取 3 次平均）

| 項目 | 標準 | 理由 |
|---|---|---|
| 風單獨 `rms` | 和櫻花相差 0.5 dB 以內（模擬值約 −67.5） | `wk`／`lpk` 相同；使用者要風很小、輕微持續。 |
| 風＋溪底噪 `rms` | 比櫻花高 0.5–2 dB | 這條溪比較大、比較近，但不能搶戲。 |
| 整體（有溪）`median` | 在櫻花 ±1.5 dB 以內 | 初夏森林和春天的熱鬧程度差不多。 |
| 整體 `p90` | 不高於櫻花 +1 dB | 兩隻歌手加近層時也不能太吵。 |
| `peak` | 不高於櫻花峰值 +1 dB，且低於 −18 dBFS | 鷦鷯、驚鳥不能嚇人。 |
| `busy` | 不高於櫻花 +3 個百分點，且低於 15% | 避免吵。 |
| 整體 `p10` | 和「風＋溪底噪」相差 3 dB 以內 | 證明仍有只剩風和溪的空檔；如果差很多，代表事件太密。 |
| 整體（無溪）`median` | 比有溪低 1–3 dB | 直式沒有溪時，整體會略安靜，但不能空掉。 |
| 森林＋點擊 `max` | 比整體 `max` 高不超過 2 dB | 晨露是點綴。 |
| 單軌 `near` 的 `p90` | 約 −47 ～ −51 | 和櫻花近處的鳥同級。 |
| 單軌 `far` 的 `p90` | 比 `near` 低 6–10 dB | 遠層真的要「遠」。 |
| 單軌 `fx` 的 `max` | 不高於 `near` 的 `p90` | 晨露、翅膀都很小聲。 |

不合格時要調的旋鈕：
- 風：`wk`、`lpk`。
- 溪：主水聲的 `g1`（0.02），第二層的 `g2`（0.004，或整段拿掉），氣泡振幅 `rr(.003,.012)`。
- 歌手：`singers[].amp`（0.075／0.065），句間的 `rr(3.5,9)`。
- 近層：`a=rr(.06,.085)`，間隔 `rr(4,10)`。
- 遠層：`rr(.04,.055)`，間隔 `rr(8,20)`。
- 蟬：`rr(.022,.03)`，間隔 `rr(35,70)`。
- 河鹿蛙：`rr(.04,.05)`。

---

## 5. 參數速查

| 項目 | 值 |
|---|---|
| `wk`／`lpk` | 0.1／0.75（同櫻花） |
| 溪 | 帶通 620 Hz × 0.02（−0.55）＋帶通 1.3 kHz × 0.004（−0.3，LFO 0.17 Hz）；氣泡每 0.025–0.1 秒，12% 一串，4% 一聲「叮」 |
| 歌手 | 大琉璃 0.075、黃眉黃鶲 0.065；唱 30–80 秒、歇 15–45 秒；句間 3.5–9 秒 |
| 近層 | 振幅 0.06–0.085，每 4–10 秒，35% 接唱，聲像 ±0.65（鷦鷯、鶺鴒在左） |
| 遠層 | 振幅 0.04–0.055（啄木鳥 0.035–0.05），每 8–20 秒 |
| 春蟬 | 0.022–0.03，每 35–70 秒，2–3 隻 |
| 河鹿蛙 | 0.04–0.05，每 25–50 秒，只在有溪時 |
| 晨露 | 每 10–25 秒 1–2 滴 |
| 點擊 | 3–7 滴，0.3–1.6 秒內；0.9 秒內只觸發一次；30% 驚鳥；附近的歌手停 3–6 秒 |
