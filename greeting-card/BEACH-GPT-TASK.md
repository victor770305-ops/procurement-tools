# 海邊場景：用網頁版 ChatGPT 生圖的工作指令

> 給「在電腦 2 上執行、可以操作瀏覽器的 Claude」的指令。
> 用使用者已登入的 ChatGPT 網頁版生圖，不要用 API。

## 你要做的事

1. 打開 Chrome 裡已登入的 https://chatgpt.com，開一個**新對話**。
2. 依序送出下面的提示詞 ★1 → ★13。
   - ★1–★3 必須在**同一個對話**。
   - ★4–★6 另開一個對話，先上傳 ★1 的成品當參考。
   - 生物和葉子（★7–★13）各自開新對話。
3. 每張圖生成完：
   1. 用 ChatGPT 的下載按鈕存成原始 PNG，不要截圖。
   2. 依「檔名」欄改名。
   3. 存到 repo 的 `greeting-card/assets/beach/`。
4. 圖不符合「檢查」欄的要求，就在同一個對話請 GPT 修正，最多重試 2 次。
5. 全部完成後：
   ```bash
   git checkout claude/blissful-gauss-opagij
   git pull origin claude/blissful-gauss-opagij
   git add greeting-card/assets/beach
   git commit -m "Add beach scene source images"
   git push -u origin claude/blissful-gauss-opagij
   ```
6. 不要改 `index.html`，程式由雲端那邊接手。

> 主圖是 JPG 的項目（scene.jpg、scene-portrait.jpg），下載後轉成品質 90 的 JPG。
> 其他一律保留 PNG。透明圖必須有真的 alpha 通道，不能是白底或棋盤格。

---

## 共同風格（每個提示詞都已內含，不用另外貼）

宮古島（沖繩）海岸，**下午 2–3 點**：
- 太陽高掛，在觀者左後上方，影子短；
- 不是夕陽，沒有鳥居、人、船、建築、文字；
- 寫實但帶一點繪畫質感，飽和但不刺眼；
- 視角略高，像站在海岸小丘上往外看。

---

## ★1 橫式主圖　檔名 `scene.jpg`　1536×1024

```
Photorealistic painterly landscape of a Miyakojima (Okinawa) coastline at 2–3 pm, high sun behind the viewer from the upper left, short shadows, bright tropical daylight. Slightly elevated viewpoint looking out to sea. Foreground: powdery white coral-sand beach with gentle footprint-free texture, a few small rounded limestone rocks. Middle: very wide area of crystal-clear shallow lagoon water — you can clearly see the white sand bottom, sunlit caustic light patterns and a few dark coral patches through the water; colour goes from pale aqua near shore to turquoise to cobalt. Far: a thin white line of breaking surf on the outer reef, then deep navy open sea, flat horizon at about 38% from the top. Sky: clear blue with a few soft cumulus clouds near the horizon. Right edge: a mushroom-shaped eroded limestone rock standing in the shallows and lush green adan (pandanus) leaves entering from the right border. Keep the LEFT third of the picture calm and simple (sky, water, sand) because text will be overlaid there. No people, no boats, no buildings, no torii, no animals, no fish, no turtles, no text, no watermark, no sunset. Landscape 3:2, 1536x1024.
```
檢查：
- 水夠透明，看得到沙底；
- 左側三分之一乾淨；
- 沒有生物或人造物；
- 不是黃昏色調。

## ★2 橫式深度圖　檔名 `depth.png`　1536×1024（接在 ★1 同一個對話）

```
Now make a depth map of exactly that image, same framing and composition, pixel-aligned. Grayscale only: nearest objects pure white, farthest (sky and horizon) black, smooth gradients in between. The beach in the foreground is near white, the lagoon fades to mid grey, the reef and open sea darker, the sky pure black. The rock and pandanus leaves on the right are bright because they are close. No texture, no colour, no text. 1536x1024.
```
檢查：
- 構圖和 ★1 完全對齊（地平線、石頭的位置）；
- 近白遠黑。

## ★3 橫式水域遮罩　檔名 `water.png`　1536×1024（接在同一個對話）

```
Now make a mask of the same image, same framing, pixel-aligned, three flat tones only: the clear shallow lagoon water where the sand bottom is visible = pure white; the deep open sea beyond the reef = 50% grey; everything else (sky, beach sand, rocks, leaves, surf line) = pure black. Hard but clean edges, no gradients except a slight soft edge at the shoreline. 1536x1024.
```
檢查：
- 只有三種色調（白、灰、黑）；
- 淺水區是白色，沙灘是黑色。

## ★4 直式主圖　檔名 `scene-portrait.jpg`　1024×1536（新對話，先上傳 ★1 的成品）

```
Using the attached image as the exact style, place and lighting reference, create a PORTRAIT version of the same Miyakojima coastline at 2–3 pm: same water colours, same sand, same sky and clouds, same kind of mushroom limestone rock and pandanus leaves. Composition for a phone screen: sky in the top 30%, horizon at about 30% from the top, outer reef surf line just below it, a large area of crystal-clear turquoise shallow lagoon filling the middle with visible sand bottom and caustics, white sand beach across the bottom 25%. Pandanus leaves entering from the upper right edge, the rock small on the right side. Keep the centre-bottom calm for text. No people, boats, buildings, torii, animals, text, or sunset. Portrait 2:3, 1024x1536.
```

## ★5 直式深度圖　檔名 `depth-portrait.png`　1024×1536（接在 ★4 同一個對話）
使用 ★2 的提示詞，把最後的尺寸改成 `1024x1536`。

## ★6 直式水域遮罩　檔名 `water-portrait.png`　1024×1536（接在同一個對話）
使用 ★3 的提示詞，把最後的尺寸改成 `1024x1536`。

---

## ★7 綠蠵龜　檔名 `turtle.png`　1024×1024 透明背景

```
A single green sea turtle seen from directly above (top-down orthographic view), head pointing straight up, all four flippers spread symmetrically in a gliding pose, realistic shell pattern in olive-brown and golden tones, soft natural lighting, as if seen through very clear water from above. Centered, filling about 70% of the frame. Fully transparent background (real alpha channel), no shadow, no water, no text. 1024x1024 PNG.
```
檢查：
- 正上方俯視；
- 頭朝上；
- 四肢左右對稱、和身體分得開；
- 背景真的透明。

## ★8 琉璃雀鯛　檔名 `fish-blue.png`　1024×1024 透明背景

```
A single small blue damselfish (Chromis viridis / sapphire blue damsel, electric cobalt blue) seen from directly above (top-down orthographic view), head pointing straight up, body straight, fins slightly spread, realistic. Centered, filling about 60% of the frame height. Fully transparent background (real alpha channel), no shadow, no water, no text. 1024x1024 PNG.
```

## ★9 銀色小魚　檔名 `fish-silver.png`　1024×1024 透明背景

```
A single small silver tropical fish (like a slender silver sardine or silverside with a faint blue-green back) seen from directly above (top-down orthographic view), head pointing straight up, body straight, realistic. Centered, filling about 60% of the frame height. Fully transparent background (real alpha channel), no shadow, no water, no text. 1024x1024 PNG.
```

---

## 選做（時間允許就做）

### 10 魟魚　檔名 `ray.png`　1024×1024 透明背景
```
A single spotted eagle ray seen from directly above (top-down orthographic view), head pointing up, wings spread flat, dark back with white spots, long thin tail pointing down. Centered. Fully transparent background (real alpha channel), no shadow, no water, no text. 1024x1024 PNG.
```

### 11 前景模糊葉子（橫式）　檔名 `fg.png`　1536×1024 透明背景
```
Out-of-focus green pandanus (adan) leaves hanging into the frame from the TOP-RIGHT corner only, as if very close to the camera, soft blur, bright tropical sunlight shining through them. They cover only the top-right ~25% of the frame; the rest is fully transparent (real alpha channel). No text. 1536x1024 PNG.
```

### 12 前景模糊葉子（直式）　檔名 `fg-portrait.png`　1024×1536 透明背景
使用 11 的提示詞，把最後的尺寸改成 `1024x1536`。

### 13 中景林投葉叢　檔名 `adan.png`　1536×1024 透明背景
```
A sharp, in-focus cluster of green pandanus (adan) leaves on a short stem entering from the RIGHT edge of the frame, long arching serrated leaves, bright 2 pm tropical sunlight, realistic. The stem base touches the right border at about one third from the top. Everything else fully transparent (real alpha channel). No text. 1536x1024 PNG.
```

---

## 完成後的檔案清單（`greeting-card/assets/beach/`）

| 必要 | 檔名 |
|---|---|
| ★ | scene.jpg、depth.png、water.png |
| ★ | scene-portrait.jpg、depth-portrait.png、water-portrait.png |
| ★ | turtle.png、fish-blue.png、fish-silver.png |
| 選做 | ray.png、fg.png、fg-portrait.png、adan.png |
