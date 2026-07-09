# Production Plan

## 生成策略
1. 每個角色先生成 Sheet A，確立角色 style anchor。
2. 再以 Sheet A 作為 reference image，生成同角色的 Sheet B 與 Sheet C，降低跨 batch 風格漂移。
3. 舞台圖獨立生成，但統一採用相同世界觀：貓咪樂園、明亮、可愛、表演感。
4. 生成後保留 prompt 文檔與 manifest，方便後續補產與程式接線。

## 本輪資產數量
- Characters: 4 cats × 3 sheets = 12 images
- Stages: 6 images
- Total raw generated images = 18

## 後續接動畫時的建議
- 將角色 sheet 經 sprite_processor 切成透明 PNG
- 為 walk 類動作另補 4 幀專用走路 sheet
- 依舞台需求拆成前景 / 背景層
- 為每個角色建立 `anim_map.json`

## Git 要求
- 所有 prompt、規格、manifest、原始圖都納入版控
- 首批資產完成後建立初始 commit
