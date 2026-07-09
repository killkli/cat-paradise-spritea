# Cat Paradise Kids Game

開啟 `index.html` 或用本機 HTTP server 啟動，即可讓小朋友控制貓咪在舞台上走路與聊天。

## 操作
- `1-4`：切換角色
- `← / →`：左右走路
- `Space`：開始 / 停止聊天
- `Enter`：下一句台詞
- `W`：揮手
- `H`：開心
- `N`：點頭

## 需求
建議使用本機 HTTP server 開啟，避免瀏覽器限制圖片載入路徑。

例如：
```bash
cd /Users/johnchen/.hermes/projects/cat-paradise-spritea
python3 -m http.server 8000
```
然後開啟：
`http://127.0.0.1:8000/game/`
