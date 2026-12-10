# 櫻花場景：用網頁版 ChatGPT 生圖的工作指令

> 用使用者 Chrome 裡已登入的 ChatGPT 網頁版生圖，不要用 API。生圖前先告知使用者。
> 成品存到 `greeting-card/assets/sakura/`。主圖轉成品質 90 的 JPG，其他保留 PNG；去背圖必須有真的 alpha 通道。

## 共同風格
春天、**午後柔光**（約下午 3 點）：
- 染井吉野櫻滿開，淡粉近白的花，枝幹深色；
- 石板小徑穿過櫻花隧道，往畫面深處延伸，盡頭有柔和的光；
- 寫實但帶一點繪畫質感，柔和、明亮、不過飽和；
- 沒有人、文字、浮水印、鳥居（鳥居是秋天場景用的）。

---

## ★1 橫式主圖　`scene.jpg`　1536×1024
```
Photorealistic painterly spring landscape: a quiet stone-slab path running straight into the distance through a tunnel of fully blooming Somei-Yoshino cherry trees, soft warm afternoon light around 3 pm, gentle glow at the far end of the path where the light comes through. Pale pink, almost white blossoms densely covering the arching branches overhead, dark textured trunks lining both sides, a few fallen petals scattered on the stone path and on the soft green moss at the edges, a low old wooden fence along the right side. Light haze in the distance, soft sunbeams filtering through the blossoms. Vanishing point slightly right of centre. Keep the LEFT third of the picture calmer and lighter (soft blossoms and sky glow, no strong details) because text will be overlaid there. No people, no torii, no buildings, no lanterns, no animals, no text, no watermark. Landscape 3:2, 1536x1024.
```
檢查：小徑往深處延伸、盡頭有光；左側三分之一乾淨；沒有人和鳥居。

## ★2 橫式深度圖　`depth.png`　1536×1024（同一個對話）
```
Now make a depth map of exactly that image, same framing and composition, pixel-aligned. Grayscale only: nearest objects pure white, farthest (the bright end of the path and the sky glow) black, smooth gradients in between. The path in the foreground is near white and fades to dark along its length; trunks are brighter than the blossoms behind them; the overhead blossoms closest to the camera are light grey. No texture, no colour, no text. 1536x1024.
```

## ★3 直式主圖　`scene-portrait.jpg`　1024×1536（新對話，先上傳 ★1 成品）
```
Using the attached image as the exact style, place and lighting reference, create a PORTRAIT version of the same cherry blossom tunnel path at 3 pm: same blossoms, trunks, stone path, fence, light. Composition for a phone screen: the stone path starts wide at the bottom centre and runs into the distance, the glowing far end at about 45% from the top, blossom canopy filling the top third. Keep the lower centre calm enough for text. No people, torii, buildings, lanterns, animals, text. Portrait 2:3, 1024x1536.
```

## ★4 直式深度圖　`depth-portrait.png`　1024×1536（接 ★3 同一個對話）
用 ★2 的提示詞，尺寸改成 `1024x1536`。

## ★5 中景櫻花枝　`branch-a.png`　1536×1024 去背（新對話）
```
A single cherry blossom (Somei-Yoshino) branch on a fully TRANSPARENT background (real alpha, no white, no checkerboard). The thick end of the branch enters from the RIGHT edge of the image at about 27% from the top, and the branch reaches toward the left with twigs densely covered in pale pink blossoms and a few small buds, slightly drooping, softly lit from the upper left. Nothing touches the top, bottom or left edges. Sharp focus, photorealistic. 1536x1024 PNG.
```
## ★6 中景櫻花枝 B　`branch-b.png`　1536×1024 去背（同一個對話）
```
Another different cherry blossom branch, same style and lighting, transparent background, but this time the thick end enters from the LEFT edge at about 27% from the top and reaches toward the right. 1536x1024 PNG.
```
程式會把 A、B 合成 2048×683 的 `branches.png`（A 在左半、根在右緣；B 在右半、根在左緣）。

## ★7 前景垂枝　`fg.png`　1536×1024 去背（新對話）
```
Foreground layer on a fully TRANSPARENT background: out-of-focus cherry blossom branches hanging down from the TOP-LEFT and TOP-RIGHT corners only, very close to the camera so they are softly blurred (shallow depth of field), pale pink blossoms with warm backlight glow. The whole centre and bottom of the image are completely transparent. 1536x1024 PNG with real alpha.
```
## ★8 前景垂枝（直式）　`fg-portrait.png`　1024×1536（同一個對話）
同 ★7，尺寸改 `1024x1536`，花枝只在上緣兩角，範圍小一點。

## V1.5.0 溪流（同一個 ChatGPT 對話接著做）
1. 上傳現有 `scene.jpg`，請它只在左側霧區加一條從遠方蜿蜒流到左下角的淺溪（清水、卵石底、漂著幾片花瓣），其他地方不動。
2. 「make a depth map of exactly this new image, same framing, pixel-aligned … The stream water surface is a smooth gradient」→ `depth.png`（疊邊緣檢查過，對齊）。
3. 「make a mask of the stream image … the stream WATER surface = pure white, everything else = pure black」→ `stream.png`（它用程式描的，頁面上是 data URL 圖，要用 atob 轉存）。
