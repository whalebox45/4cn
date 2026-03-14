# 4cn - Connect Four Game Python CLI with MCTS AI

這是一個利用 MCTS (蒙地卡羅樹搜尋演算法) 的 Connect Four 遊戲 AI 對戰 CLI 程式。

# 主要功能
- 玩家可以選擇先手或後手。
- AI 會根據 MCTS 演算法計算最佳下一步。
- 遊戲過程可以顯示 AI 的勝率和一些幽默嘲諷（？）

# 使用說明

以下根據程式碼內容撰寫完整使用說明：

---

## 環境需求

- Python 3.9 或以上版本
- 安裝必要套件：

```sh
pip install tqdm
```

---

## 啟動遊戲

```sh
python main.py
```

---

## 命令列參數

| 參數 | 說明 | 範例 |
|------|------|------|
| `--iterations N` | 設定 MCTS 模擬次數，預設為 `1000`，數字越高 AI 越強但越慢 | `--iterations 5000` |
| `--stats` | 顯示 AI 每步的勝率估計（例如：`AI chooses column 4 with estimated win rate 73.21%`） | `--stats` |
| `--trashtalk` | 開啟 AI 嘲諷模式，AI 會依據勝率說不同的話 | `--trashtalk` |
| `--progressbar` | 顯示 MCTS 運算進度條 | `--progressbar` |

### 範例：開啟所有功能

```sh
python main.py --iterations 3000 --stats --trashtalk --progressbar
```

---

## 遊戲流程

1. 啟動後選擇是否先手（輸入 `y` / `n`）
2. 輪到玩家時，輸入欄位編號 `1`～`7` 落子
3. AI 會自動計算並落子
4. 直到有人連成四子或棋盤填滿為止

---

## AI 嘲諷語句對照（`--trashtalk`）

| AI 勝率估計 | 嘲諷內容 | 翻譯 |
|------------|---------|---------|
| > 80% | *"Git gud, human!"* | *"強一點吧，人類！"* |
| > 60% | *"You're not gonna win this one lolz."* | *"你這局贏不了啦，哈哈。"* |
| > 40% | *"Hmm, nice try, human. But you still sweatin' a bit, huh?"* | *"嗯，不錯的嘗試，人類。但你還是有點緊張吧，嗯？"* |
| ≤ 40% | *"Not bad, eh? Try beat me, I dare ya!"* | *"不錯嘛？試著打敗我吧，你有種就來啊！"* |