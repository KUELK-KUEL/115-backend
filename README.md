# 115-backend
#第一次API回應
    #"id": "call-db4a6850-c97a-440c-85de-65e5d323c3af",
    #"type": "function",
    #"function": {
    #"name": "http_get",
    #"arguments": "{\"url\":\"https://example.com\"}"
---
    #第一次 API 回應:AI 使用 http_get 工具取得網頁資料。
    #工具執行:透過 Python 的 requests.get() 執行 HTTP GET，取得 status: 200 和網站中的文字。 
    #第二次 API 請求:將工具執行結果透過 messages 傳回模型，使用第一次 API 回傳的id。
    #第二次 API 回應:取得 AI 最後的回答，說明 example.com 網頁內容。