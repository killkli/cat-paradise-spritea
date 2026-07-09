# Production Plan

## 生成策略
1. 每個角色先生成 Sheet A，確立角色 style anchor。
2. 再以 Sheet A 作為 reference image，生成同角色的 Sheet B 與 Sheet C，降低跨 batch 風格漂移。
3. **後續任何新角色 sprite 補產，一律使用該角色既有 sprite 當 `image edit` / reference input，不可只靠純文字 prompt。**
4. 生成新 sheet 時，prompt 要明寫 `same character identity, same outfit, same proportions`，並沿用原角色 sheet 當風格錨點。
5. 舞台圖獨立生成，但統一採用相同世界觀：貓咪樂園、明亮、可愛、表演感。
6. 生成後保留 prompt 文檔與 manifest，方便後續補產與程式接線。

## 角色一致性硬規則
- 新增角色動作時，優先使用該角色的 `cat_<name>_sheet_a.png` 作為 image edit input。
- 若要補產多張新 sheet，先從同一張既有角色圖出發，避免每張都重新文字生圖。
- 禁止使用「same style as before」這種純文字假設一致性；必須提供原角色圖。
- 若 image edit 結果偏移，應改寫 prompt 後重生，不要混用不同風格版本進入正式資產庫。

## 本輪資產數量
- Characters: 4 cats × 3 sheets = 12 images
- Stages: 6 images
- Total raw generated images = 18

## Advanced Pack v1
- 4 cats × 1 advanced sheet (Sheet D) = 4 additional images
- Advanced actions: `nod`, `surprised`, `raise_hand`, `point_right`
- All Sheet D generations must use the original character sheet as image-edit input, with prior sheets as reference images where available.

## 後續接動畫時的建議
- 將角色 sheet 經 sprite_processor 切成透明 PNG
- 為 walk 類動作另補 4 幀專用走路 sheet
- 依舞台需求拆成前景 / 背景層
- 為每個角色建立 `anim_map.json`

## Git 要求
- 所有 prompt、規格、manifest、原始圖都納入版控
- 首批資產完成後建立初始 commit
