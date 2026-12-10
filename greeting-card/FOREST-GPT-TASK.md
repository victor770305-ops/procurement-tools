# 森林場景：用網頁版 ChatGPT 生圖的工作指令

> 使用者已確認：森林是**初夏、早上約 9 點的原始老杉林**（屋久島那種），不下雪。主圖 ★1 已定稿（`assets/forest/scene.jpg`，原檔 `D:\ai數據追蹤\_temp\forest-calm.png`）。
> 用使用者 Chrome 裡已登入的 ChatGPT 網頁版生圖，不要用 API。**生圖前先告知使用者。**
> 成品存到 `greeting-card/assets/forest/`。主圖（scene.jpg、scene-portrait.jpg）轉成品質 90 的 JPG，其他保留 PNG。去背圖必須有真的 alpha 通道，不能是白底或棋盤格。

## 對話分組

- ★1–★3 **同一個對話**（主圖、深度、溪水遮罩要對齊同一張圖）：https://chatgpt.com/c/6b1a628d-9e70-83ee-88b4-98329b20819a
- ★4–★6 另開一個對話，先上傳 ★1 的成品當參考。
- ★7–★8 另開一個對話（前景垂枝）。
- ★9–★10 另開一個對話（中景青楓枝）。
- 不同組可以開幾個分頁平行生圖。圖不符合「檢查」就在同一個對話請 GPT 修正，最多重試 2 次。

---

## 共同風格

初夏、**早上約 9 點，低角度逆光**的原始杉林：
- 巨大、長滿青苔的老杉樹（屋久杉那種），根盤露出地面，樹幹紅褐色有深縱紋；
- 一條鋪滿杉葉的林間小徑往深處延伸，盡頭是發亮的晨霧；
- 太陽在畫面右上的樹冠缺口裡，光束穿過霧斜射下來（逆光）；
- 一條清澈的小溪從左側霧中流到左下角，水中有長滿青苔的圓石；
- 地面是青苔、蕨類和小樹苗，新綠；
- **左側三分之一要平靜**（橫式會疊文字）：只有柔和的霧、遠處淡淡的樹影和溪面；
- 寫實帶繪畫質感；沒有人、動物、文字、浮水印、鳥居、石燈籠、建築；空中不要有飄落的葉子（粒子由程式畫）。

---

## ★1 橫式主圖　`scene.jpg`　1536×1024　✅ 已完成

構圖（深度圖與程式設定要對照）：
- 溪流：左側中段（約 x 250, y 690）流到左下角（x 0–500, y 1024），水中有 6–7 顆青苔石；
- 近景樹幹：中左一根大杉（x ≈ 480–680，從頂端到 y ≈ 600）、中間一個長了樹苗的老樹頭（x ≈ 620–830, y ≈ 450–660）、右側兩根巨杉（x ≈ 1080–1300、1300–1536，根盤伸到底部）；
- 太陽約 (1080, 155)，小徑盡頭的亮霧約 (1010, 480)。

## ★2 橫式深度圖　`depth-gpt.png` → 處理後 `depth.png`（接在 ★1 同一個對話）

```
Now make a depth map of exactly that last image (the calm-left version), same framing and composition, pixel-aligned. Grayscale only: nearest objects pure white, farthest (the bright glowing mist at the far end of the path, and the misty forest on the left) black, smooth gradients in between. The mossy ground, ferns, the path and the stream in the foreground are near white at the bottom edge and fade darker into the distance; the stream water is a smooth gradient with no texture. Each big cedar trunk and the old stump is ONE flat, uniform tone for its whole height (no bark or moss texture), brighter than everything behind it; the two huge trunks on the right are the brightest. Foliage and canopy are soft, smooth tones with no fine leaf detail. No texture, no colour, no text. 1536x1024.
```
檢查：近白遠黑；樹幹整塊；用下面的「疊邊緣檢查」看對齊。

## ★3 橫式溪水遮罩　`stream.png`（接在同一個對話）

```
Now make a mask of exactly that same image (the calm-left version), same framing, pixel-aligned, two flat tones only: the stream WATER surface = pure white; everything else = pure black, including every moss-covered stone in the water, the mossy banks, the ferns, the path and the trees. Clean edges, no gradients, no text. 1536x1024.
```
檢查：只有黑白；水中青苔石挖空；疊在 ★1 上對得上。GPT 常用程式畫遮罩（data URL），用 atob 方法存。若 GPT 對不準，改由程式依主圖顏色自己畫（水面偏灰亮、低彩度，石頭和岸是高彩度綠）。

## ★4 直式主圖　`scene-portrait.jpg`　1024×1536（新對話，先上傳 ★1）

```
Using the attached image as the exact style, place and lighting reference, create a PORTRAIT version of the same ancient, moss-covered Japanese cedar forest in early summer at 9 am: same huge mossy trunks with exposed roots, the old stump with a sapling, ferns, the needle-covered path, the clear stream with mossy stones, morning mist and low golden backlight with god-rays from the upper right. Composition for a phone screen: the path starts at the bottom centre-right and runs into the distance, the glowing far end at about 45% from the top with the sun in a gap in the canopy above it; huge trunks rise on both sides and the canopy closes the top fifth; the stream comes out of the mist and curves out at the lower LEFT edge. Keep the upper-left area soft mist and the lower centre calm enough for text. No falling leaves, no people, animals, torii, lanterns, buildings, text or watermark. Portrait 2:3, 1024x1536.
```

## ★5 直式深度圖　`depth-portrait-gpt.png` → `depth-portrait.png`
★2 的提示詞（拿掉 "the calm-left version"），尺寸改 `1024x1536`。

## ★6 直式溪水遮罩　`stream-portrait.png`
★3 的提示詞，尺寸改 `1024x1536`。

---

## ★7 前景垂枝（橫式）　`fg.png`　1536×1024 去背（新對話）

```
Foreground layer on a fully TRANSPARENT background (real alpha channel, no white, no checkerboard): out-of-focus Japanese cedar sprigs and a few fresh green Japanese maple leaves (aomomiji), hanging down from the TOP-LEFT and TOP-RIGHT corners only, very close to the camera so they are softly blurred (shallow depth of field), backlit by warm morning sun so the maple leaves glow translucent yellow-green. The whole centre and bottom of the image are completely transparent. The top-left cluster is small. No text. 1536x1024 PNG with real alpha.
```
檢查：真的透明；只在上緣兩角；左上那叢小。

## ★8 前景垂枝（直式）　`fg-portrait.png`　1024×1536（接 ★7）
同 ★7，尺寸改 `1024x1536`，範圍小一點。

## ★9 中景青楓枝 A　`branch-a.png`　1536×1024 去背（新對話）

```
A single fresh-green Japanese maple branch (aomomiji) in early summer on a fully TRANSPARENT background (real alpha, no white, no checkerboard). The thick end of the branch enters from the RIGHT edge of the image at about 27% from the top and reaches toward the left with a few smaller twigs, carrying delicate translucent yellow-green leaves, strongly backlit by warm morning sun so the leaves glow. Nothing touches the top, bottom or left edges. Sharp focus, photorealistic, no text. 1536x1024 PNG.
```
檢查：根在右緣約上方 27%；其他三邊沒碰到；真 alpha。

## ★10 中景青楓枝 B　`branch-b.png`（接 ★9）

```
Another different fresh-green Japanese maple branch, same style and lighting, transparent background, but this time the thick end enters from the LEFT edge at about 27% from the top and reaches toward the right. Nothing touches the top, bottom or right edges. 1536x1024 PNG.
```

程式端把 A、B 各縮成約 1024×683，拼成 2048×683 的 `branches.png`（A 左半、B 右半），和櫻花一樣。`branch-a/b.png` 不部署。

---

## 下載方法

Chrome 下載資料夾是 `D:\ai數據追蹤\_temp`。
- 一般生成圖：頁面裡 `fetch(img.src)` → blob → `a.download`。
- 程式產生的圖（`data:image/png;base64,...`）：`atob` 轉 Uint8Array → Blob → `a.download`。

## 深度圖處理（務必照做）

1. **疊邊緣檢查**：主圖邊緣用紅色疊到深度圖上，紅線要貼著樹幹與溪岸；偏移超過約 10 px 先請 GPT 重做，還是偏就用主圖抓樹幹重組。
2. **平滑**：絕對不能直接用 GPT 原圖。`tools/fixdepth-forest.py`：遠近底大幅模糊（約 28px），近景樹幹整塊當近景、上端融入樹冠，溪面保持平滑漸層。直式也要平滑。

## 完成後的檔案清單（`greeting-card/assets/forest/`）

| ★ | 檔名 | 尺寸 | 備註 |
|---|---|---|---|
| ★1 | scene.jpg | 1536×1024 | ✅ |
| ★2 | depth.png | 1536×1024 | 平滑後 |
| ★3 | stream.png | 1536×1024 | 白＝水面 |
| ★4 | scene-portrait.jpg | 1024×1536 | |
| ★5 | depth-portrait.png | 1024×1536 | 平滑後 |
| ★6 | stream-portrait.png | 1024×1536 | |
| ★7 | fg.png | 1536×1024 | 真 alpha |
| ★8 | fg-portrait.png | 1024×1536 | 真 alpha |
| （程式） | branches.png | 2048×683 | A、B 拼接 |
