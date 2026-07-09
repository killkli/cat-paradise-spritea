# Cat Paradise Sprite Asset Spec

## 風格總則
- 2D flat cartoon / clean vector-like illustration
- 統一使用高彩度但柔和的親子向配色
- 角色與舞台都避免寫實質感，偏可愛遊樂園 / 舞台表演感
- 角色 sprite sheet 一律為 **2x2 grid**
- 背景一律 **100% solid magenta `#FF00FF`**
- 無文字、無格線、無額外標籤

## 角色規格

### 一致性規則
- 後續補產新動作時，必須使用該角色既有 sprite sheet 作為 image edit 或 reference image。
- 不接受只靠文字重述角色外觀來補產正式資產。
- 正式納入資產庫前，新產 sheet 必須與原角色在配色、臉型、配件、比例上保持一致。

### 共通要求
- full body, same cat identity in every cell
- body fills around 60% of each cell
- no limb crossing cell edge
- cute mascot proportions, large head, short limbs, expressive tail
- 眼睛大而清楚，表情適合教學與舞台演出

### 角色 01 — Mochi
- 奶油白布偶貓
- 藍眼睛
- 淡粉耳內側
- 薄荷綠小領結
- 主持人 / 迎賓感

### 角色 02 — Tiger
- 橘色虎斑貓
- 琥珀眼睛
- 深橘條紋
- 紅色圍巾
- 冒險 / 帶動氣氛

### 角色 03 — Luna
- 灰藍短毛貓
- 黃綠眼睛
- 紫色星星髮夾
- 紫色小披肩
- 優雅 / 魔法舞台感

### 角色 04 — Cocoa
- 黑白燕尾服貓
- 金色眼睛
- 黃色蝴蝶結
- 活潑 / 喜劇節奏

## 動作分組

### Sheet A — Talk + Idle
1. talk_1 — 嘴開、單手抬起
2. talk_2 — 嘴更開、雙手張開
3. talk_3 — 嘴微閉、尾巴輕揚
4. idle — 中性站姿、自然呼吸

### Sheet B — Teaching Gestures
1. explain — 雙手向外講解
2. point_up — 向上指示舞台上方或招牌
3. point_left — 向左指向道具或黑板
4. count — 舉爪數數

### Sheet C — Expressive / Motion
1. wave — 揮爪打招呼
2. think — 托腮思考
3. happy — 開心跳起 / 慶祝姿勢
4. walk — 側身踏步一格，適合作為走路循環基底

### Sheet D — Advanced Interaction
1. nod — 點頭認同、眼神溫和
2. surprised — 驚訝反應、耳朵立起
3. raise_hand — 舉爪發問 / 搶答
4. point_right — 向右指向舞台另一側

## 舞台 / 場景規格

所有舞台圖皆為單張背景 sprite，統一 16:9 構圖、無角色。

1. `main_stage`：中央演出舞台、彩燈、貓掌霓虹招牌
2. `cozy_cushion_lounge`：貓抓板、抱枕、軟墊休息區
3. `snack_garden_cafe`：點心桌、魚餅乾、花園座位
4. `moonlight_music_stage`：月光、音符燈串、小型樂隊舞台
5. `rocket_climber_zone`：太空火箭貓跳台、攀爬塔、隧道
6. `royal_cat_castle_stage`：城堡舞台、紅毯、皇冠裝飾

## 命名規則
- 角色 sheet：`cat_<name>_sheet_[a|b|c|d].png`
- 舞台：`stage_<scene>.png`

## 後續可延伸
- 可將 Sheet C 的 walk 單獨擴充成 4-frame walk sheet
- 可再補 `bow`, `dance`, `sit`, `walk_2` 等動作
- 可把舞台拆成 foreground / midground / background 分層
