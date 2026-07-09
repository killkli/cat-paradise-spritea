# Tablet + Depth Movement Upgrade Spec

## 目標
把現有鍵盤版原型升級成平板友善版本，並支援舞台前後移動。

## 互動升級
- 大型觸控按鈕，適合小朋友直接點擊
- 左右移動按鈕
- 前進 / 後退按鈕
- 聊天、下一句、揮手、開心、點頭按鈕
- 角色卡維持可點選

## 舞台前後移動
- `前進`：角色往觀眾方向移動，`y` 變大，`scale` 變大
- `後退`：角色往舞台後方移動，`y` 變小，`scale` 變小
- 視覺上前後移動都要有**獨立 sprite**，不能共用同一組反向播放
- `往後走` 使用 `walk_away`（背對觀眾往舞台深處）
- `往前走` 使用 `walk_toward`（面向觀眾往舞台前方）

## 新增 sprite 規格
每隻角色新增 `Sheet E — walk_away`
1. walk_away_1 — 背面右腳前
2. walk_away_2 — 背面交錯
3. walk_away_3 — 背面左腳前
4. walk_away_4 — 背面收回

每隻角色新增 `Sheet F — walk_toward`
1. walk_toward_1 — 正面右腳前
2. walk_toward_2 — 正面交錯
3. walk_toward_3 — 正面左腳前
4. walk_toward_4 — 正面收回

## 驗收
- 平板上可點擊大按鈕操作
- 角色可左右與前後移動
- 前後移動時有 scale 深度變化
- 後退時使用背面 sprite
- 前進時使用獨立的正面 `walk_toward` sprite
- 四隻貓仍同台可見
