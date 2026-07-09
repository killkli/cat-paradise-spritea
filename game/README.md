# Cat Paradise Kids Game

平板友善版已支援：
- 點選角色卡切換主控貓咪
- 大按鈕觸控左右移動
- 大按鈕觸控前進 / 後退（舞台深度移動）
- 聊天、下一句、揮手、開心、點頭

## 觸控操作
- 左走 / 右走：左右平移
- 後退：角色往舞台後方移動，縮小
- 前進：角色往舞台前方移動，放大，並使用獨立 `walk_toward` 正面走路 sprite
- 聊天：開始 / 停止聊天
- 下一句：切換台詞

## 鍵盤備援
- `1-4`：切換角色
- `← / →`：左右走路
- `↑ / ↓`：前後走路
- `Space`：聊天
- `Enter`：下一句
- `W`：揮手
- `H`：開心
- `N`：點頭

## 啟動
```bash
cd /Users/johnchen/.hermes/projects/cat-paradise-spritea
python3 -m http.server 8000 --bind 0.0.0.0
```

開啟：
- 本機：`http://127.0.0.1:8000/game/`
- 區網：`http://192.168.1.121:8000/game/`
