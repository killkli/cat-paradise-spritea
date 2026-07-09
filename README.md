# Cat Paradise Spritea

以 `sprite-based-character-animation` 技能為基礎建立的貓咪樂園 sprite 專案。

## 目標
- 建立可直接延伸為動畫專案的貓咪角色 sprite 資產
- 建立多個貓咪樂園舞台 / 場景 sprite
- 保留原始生成圖、prompt、規格文件與 manifest
- 使用 Git 版控管理整套資產

## 目錄
- `docs/asset-spec.md`：角色、動作、舞台規格
- `docs/production-plan.md`：生成策略與命名規則
- `prompts/`：各角色與舞台 prompt
- `sprites/raw/characters/`：角色 grid sheets
- `sprites/raw/stages/`：舞台 / 場景圖
- `sprites/processed/`：後續切圖或處理後資產預留
- `output/manifest.json`：資產清單

## 本次建立內容
- 4 個可選貓咪角色
- 每角色 3 張 2x2 grid sheet（共 12 動作位）
- 6 個貓咪樂園舞台 / 場景 sprite

## 角色名單
1. Mochi — 奶油白布偶貓主持人
2. Tiger — 橘虎斑冒險貓
3. Luna — 灰藍短毛優雅貓
4. Cocoa — 黑白燕尾服活力貓

## 標準動作組
- talk_1
- talk_2
- talk_3
- idle
- explain
- point_up
- point_left
- count
- wave
- think
- happy
- walk
