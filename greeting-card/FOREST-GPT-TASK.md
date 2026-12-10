# 森林場景：用網頁版 ChatGPT 生圖的工作指令

> **待使用者確認的假設**：季節列最後一格是「森林」（`data-s="forest"`，圖示是杉樹），本文件**暫定為「冬・雪中杉林」**，湊成春櫻、夏海、秋楓、冬雪四季。使用者還沒確認，生圖前請先問一次。
> **非冬季的備案**：改成「初夏晨霧的杉木林」：清晨薄霧、新綠苔蘚、從杉木間斜射的光束，溪流是不結冰的清水。結構和下面完全一樣，只要把提示詞裡的 snow、ice、frozen、winter 換成 morning mist、fresh green moss、early summer。

> 用使用者 Chrome 裡已登入的 ChatGPT 網頁版生圖，不要用 API。**生圖前先告知使用者。**
> 成品存到 `greeting-card/assets/forest/`。主圖（scene.jpg、scene-portrait.jpg）轉成品質 90 的 JPG，其他保留 PNG。去背圖必須有真的 alpha 通道，不能是白底或棋盤格。
> 不要改 `index.html`。程式、`.assetsignore` 和 git 都交回主工作階段處理。

## 你要做的事

1. 打開 Chrome 裡已登入的 https://chatgpt.com，開一個**新對話**。
2. 依序送出下面的提示詞 ★1 → ★10，對話分組如下：
   - ★1–★3 **同一個對話**（主圖、深度、溪水遮罩要對齊同一張圖）。
   - ★4–★6 另開一個對話，先上傳 ★1 的成品當參考。
   - ★7–★8 另開一個對話（前景垂枝）。
   - ★9–★10 另開一個對話（中景杉枝）。
   - 不同組可以開幾個分頁平行生圖。
3. 每張圖生成後：
   1. 用下面「下載方法」存原始檔，不要截圖。
   2. 依「檔名」改名，存到 `greeting-card/assets/forest/`。
4. 圖不符合「檢查」的要求，就在同一個對話請 GPT 修正，最多重試 2 次。
5. 深度圖存好後，一定要做「深度圖處理」那一節的**對齊檢查**和**平滑**，不能直接用 GPT 原圖。

---

## 共同風格（每個提示詞都已內含，不用另外貼）

冬天、**早上約 9 點，低角度逆光**：
- 高大筆直的日本杉（sugi），樹幹深紅褐色、樹皮有縱紋，枝葉積雪；
- 一條積雪的小徑在杉林間往畫面深處延伸，盡頭有柔和的亮光；
- 太陽在小徑盡頭後方偏右、位置低，光束穿過樹幹之間的薄霧斜射下來（逆光）；
- 一條半結冰的小溪從遠方蜿蜒流到左下角：中間是深色流動的清水，兩岸有冰緣和積雪；
- 寫實但帶一點繪畫質感，雪不要過曝、保留細節；冷藍陰影＋暖金逆光；
- **左側三分之一要平靜**（橫式會疊文字）：只放柔和的雪面、霧和溪面，不要強烈細節；
- 沒有人、動物、文字、浮水印、鳥居、石燈籠、建築、版權角色。
- 落雪由程式繪製（像櫻花瓣），**圖上不要有飄雪**，免得和粒子重複。

---

## ★1 橫式主圖　檔名 `scene.jpg`　1536×1024

```
Photorealistic painterly winter landscape: a quiet snow-covered footpath running straight into the distance through a forest of tall, straight Japanese cedar trees (sugi), around 9 am. Low morning sun BEHIND the forest, slightly right of centre at the far end of the path, strong backlight: golden god-rays slant down between the trunks through a thin, cold mist, and the far end of the path glows softly. Deep reddish-brown cedar trunks with vertical bark texture line both sides; their dark green foliage is heavily laden with fresh snow. Two or three large trunks stand close to the camera on the RIGHT side; more trunks recede into the mist. A small, half-frozen stream winds from the far distance into the LOWER LEFT corner: dark, clear, flowing water in the middle with a few snow-capped stones, thin ice shelves and soft snow along both banks. Cool blue shadows on the snow, warm gold light, snow not overexposed, fine detail kept. Vanishing point slightly right of centre. Keep the LEFT third of the picture calm and simple (soft snow, mist and the quiet stream surface, no strong details) because text will be overlaid there. No falling snow in the air, no people, no animals, no torii, no stone lanterns, no buildings, no signs, no text, no watermark. Landscape 3:2, 1536x1024.
```
檢查：
- 小徑往深處延伸，盡頭有光，有看得出來的光束；
- 是逆光（光源在畫面深處，不是觀者背後）；
- 左側三分之一乾淨，溪流在左下角且水面平順；
- 右側有 2–3 棵明顯的近景大樹幹（之後深度圖要整塊抓出來）；
- 空中沒有飄雪；沒有人、動物、鳥居、燈籠。

## ★2 橫式深度圖　檔名 `depth-gpt.png`　1536×1024（接在 ★1 同一個對話）

```
Now make a depth map of exactly that image, same framing and composition, pixel-aligned. Grayscale only: nearest objects pure white, farthest (the bright glowing end of the path and the misty background) black, smooth gradients in between. The snowy path and the stream in the foreground are near white and fade to dark along their length; the stream water surface is a smooth gradient with no texture. Each cedar trunk is ONE flat, uniform tone for its whole height (no bark texture), brighter than everything behind it; the large trunks on the right are the brightest. Snow-laden foliage is a soft, smooth tone slightly darker than its own trunk, with no fine leaf detail. No texture, no colour, no text. 1536x1024.
```
檢查：
- **疊邊緣檢查**（見下一節）：樹幹、小徑邊緣、溪岸要和 ★1 對齊；
- 近白遠黑，小徑盡頭最黑；
- 這張是原始檔，命名 `depth-gpt.png`，**處理後**才存成 `depth.png`。

## ★3 橫式溪水遮罩　檔名 `stream.png`　1536×1024（接在同一個對話）

```
Now make a mask of exactly the same image, same framing, pixel-aligned, two flat tones only: the OPEN flowing stream WATER surface = pure white; everything else = pure black, including the snow-capped stones in the water, the ice shelves along the banks, the snow, the path and the trees. Clean edges, no gradients, no text. 1536x1024.
```
檢查：
- 只有黑白兩色；
- 只有流動的水面是白的，水中石頭、冰緣、雪岸都是黑的（石頭要挖空）；
- 疊在 ★1 上位置對得上；
- GPT 常用程式畫遮罩，頁面上會是 data URL 圖，要用下面 atob 的方法存檔。

## ★4 直式主圖　檔名 `scene-portrait.jpg`　1024×1536（新對話，先上傳 ★1 的成品）

```
Using the attached image as the exact style, place and lighting reference, create a PORTRAIT version of the same snowy Japanese cedar forest at 9 am: same trunks, snow-laden foliage, snowy footpath, half-frozen stream, mist and low golden backlight with god-rays. Composition for a phone screen: the snowy path starts wide at the bottom centre and runs into the distance, the glowing far end at about 45% from the top with the sun just behind it; tall cedar trunks rise on both sides with snowy foliage closing the top third; the stream enters from the far distance and curves out at the lower LEFT edge. Keep the lower centre calm enough for text. No falling snow in the air, no people, animals, torii, stone lanterns, buildings, text or watermark. Portrait 2:3, 1024x1536.
```
檢查：同 ★1（光束、逆光、小徑延伸、沒有飄雪），另外下半中間要平靜。

## ★5 直式深度圖　檔名 `depth-portrait-gpt.png`　1024×1536（接在 ★4 同一個對話）
使用 ★2 的提示詞，把最後的尺寸改成 `1024x1536`。
檢查同 ★2；處理後才存成 `depth-portrait.png`。

## ★6 直式溪水遮罩　檔名 `stream-portrait.png`　1024×1536（接在同一個對話）
使用 ★3 的提示詞，把最後的尺寸改成 `1024x1536`。
（櫻花的溪流只有橫式；這次直式也有溪，所以一起做。若使用者決定直式不放溪流，★4 提示詞拿掉 stream 那句、這張跳過。）

---

## ★7 前景垂枝（橫式）　檔名 `fg.png`　1536×1024 去背（新對話）

```
Foreground layer on a fully TRANSPARENT background (real alpha channel, no white, no checkerboard): out-of-focus Japanese cedar branch tips heavily laden with snow, hanging down from the TOP-LEFT and TOP-RIGHT corners only, very close to the camera so they are softly blurred (shallow depth of field), with a warm golden backlight glow on the snow edges. The whole centre and bottom of the image are completely transparent. The snow must stay opaque white, not cut out as background. No falling snow, no text. 1536x1024 PNG with real alpha.
```
檢查：
- 真的透明（放到深色底上看）；
- **雪本身沒被當成白底去掉**；
- 只在上緣兩角，中間和下方全透明；
- 左上那叢不要太大（橫式左側要放文字）。

## ★8 前景垂枝（直式）　檔名 `fg-portrait.png`　1024×1536 去背（接在 ★7 同一個對話）
同 ★7，尺寸改 `1024x1536`，杉枝只在上緣兩角，範圍小一點。

## ★9 中景杉枝 A　檔名 `branch-a.png`　1536×1024 去背（新對話）

```
A single Japanese cedar (sugi) branch on a fully TRANSPARENT background (real alpha, no white, no checkerboard). The thick end of the branch enters from the RIGHT edge of the image at about 27% from the top, and the branch reaches toward the left, slightly drooping under clumps of fresh snow on its dark green needle sprays, softly backlit with a warm golden rim light from the upper left. The snow must stay opaque white, not cut out as background. Nothing touches the top, bottom or left edges. Sharp focus, photorealistic, no falling snow, no text. 1536x1024 PNG.
```
檢查：
- 根部確實貼在**右緣**、約上方 27% 處；
- 其他三邊都沒碰到；
- 真 alpha，雪沒被去掉。

## ★10 中景杉枝 B　檔名 `branch-b.png`　1536×1024 去背（接在 ★9 同一個對話）

```
Another different snow-laden Japanese cedar branch, same style and lighting, transparent background, but this time the thick end enters from the LEFT edge at about 27% from the top and reaches toward the right. Nothing touches the top, bottom or right edges. 1536x1024 PNG.
```
檢查：根部貼在**左緣**，其他同 ★9。

程式端會把 A、B 各縮成約 1024×683，拼成 2048×683 的 `branches.png`（A 在左半、根在右緣；B 在右半、根在左緣），和櫻花一樣。`branch-a.png`、`branch-b.png` 原圖不部署。

---

## 下載方法

Chrome 下載資料夾是 `D:\ai數據追蹤\_temp`，下載後再搬到 `greeting-card/assets/forest/` 並改名。

**一般生成圖**（`<img>` 的 src 是網址）：在 ChatGPT 頁面的主控台執行，用 fetch 取 blob 再用 a.download 存檔：
```js
(async()=>{const img=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>=1000).pop();
const b=await (await fetch(img.src)).blob();const a=document.createElement('a');
a.href=URL.createObjectURL(b);a.download='scene.png';a.click();})()
```
**程式產生的圖**（src 是 `data:image/png;base64,...`，遮罩常是這種）：用 atob 轉成二進位再存：
```js
(()=>{const img=[...document.querySelectorAll('img')].filter(i=>i.src.startsWith('data:image')).pop();
const [h,d]=img.src.split(',');const bin=atob(d);const u=new Uint8Array(bin.length);
for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([u],{type:h.slice(5).split(';')[0]}));
a.download='stream.png';a.click();})()
```
下載後確認尺寸對（1536×1024 或 1024×1536），主圖再轉成品質 90 的 JPG。

---

## 深度圖處理（教訓，務必照做）

### 1. 疊邊緣檢查對齊
GPT 的深度圖常沒對齊（櫻花橫式主樹幹偏了 110–150 px）。把主圖的邊緣用紅色疊到深度圖上看：
```bash
python -c "import sys;from PIL import Image,ImageFilter;s=Image.open(sys.argv[1]).convert('L').filter(ImageFilter.FIND_EDGES).point(lambda v:255 if v>40 else 0);d=Image.open(sys.argv[2]).convert('RGB').resize(s.size);Image.composite(Image.new('RGB',s.size,(255,0,0)),d,s).save(sys.argv[3])" scene.jpg depth-gpt.png check.png
```
（`check.png` 放暫存資料夾，不要放進 assets。）
- 紅線要貼著深度圖裡的樹幹邊、小徑邊、溪岸；
- 偏移超過約 10 px：先在同一個對話請 GPT 重做一次；還是偏，就照下一步用主圖重組近景樹幹（櫻花 V1.4.0 就是從主圖抓暗色樹幹當近景）。

### 2. 平滑：**絕對不能直接用 GPT 原圖**
GPT 深度圖的枝葉細節太碎，滑鼠一動樹會像液化（櫻花 V1.5.1 的問題）。做法照 `tools/fixdepth-sakura.py`：
- **遠近底**：把近景主樹幹用左右的值內插抹掉，再大幅高斯模糊（約 28px），讓樹冠和遠景只剩平滑的遠近；
- **主樹幹**：GPT 深度裡亮的樹幹部分，補洞後**整塊**當近景（整塊一起移，不變形），上端漸漸融入樹冠；
- 溪水面保持平滑漸層。

注意：`fixdepth-sakura.py` 的樹幹範圍是寫死的（x 600–900、y≥330），森林有好幾根近景樹幹，要另外複製一份 `tools/fixdepth-forest.py`，依實際圖片改成多個樹幹框。**直式深度圖也要平滑**，不要因為對得準就直接用。

處理後輸出 `depth.png`、`depth-portrait.png`；`depth-gpt.png`、`depth-portrait-gpt.png` 原檔留著備查、不部署。

---

## 完成後的檔案清單（`greeting-card/assets/forest/`）

| ★ | 檔名 | 尺寸 | 備註 |
|---|---|---|---|
| ★1 | scene.jpg | 1536×1024 | JPG 品質 90 |
| ★2 | depth-gpt.png → depth.png | 1536×1024 | 對齊檢查＋平滑後才是 depth.png |
| ★3 | stream.png | 1536×1024 | 白＝流動水面，黑＝其他 |
| ★4 | scene-portrait.jpg | 1024×1536 | JPG 品質 90 |
| ★5 | depth-portrait-gpt.png → depth-portrait.png | 1024×1536 | 同 ★2 |
| ★6 | stream-portrait.png | 1024×1536 | 同 ★3 |
| ★7 | fg.png | 1536×1024 | 真 alpha |
| ★8 | fg-portrait.png | 1024×1536 | 真 alpha |
| ★9 | branch-a.png | 1536×1024 | 根在右緣，不部署 |
| ★10 | branch-b.png | 1536×1024 | 根在左緣，不部署 |
| （程式） | branches.png | 2048×683 | A、B 拼接 |
