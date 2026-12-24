# AI 讀書卡片產生器

貼上一段課堂筆記、選擇難度，系統請 Groq 產生 3 張「問題／答案」複習卡片。

## 執行

1. `py -m pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `py app.py`（沒有 key：`py app.py --fake`）

## 測試

`py -m pytest -q`（不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| config.py | 設定 |
| ai_client.py | AI 呼叫（真的 Groq 與假的 AI） |
| service.py | 應用邏輯 |
| app.py | 介面 |

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
|---|---|---|---|
| 0A（組長） | 黃建鴻 | 411312197 | Josh0814 |
| 0B | 蕭安均 | 411312333 | Anjun1210 |
| 0C | 賴期騰 | 411312171 | 0213Evan |
| 0D | 朱晉呈 | 411322435 | JinC1102 |
