import json

import week4_multi_tools as agent

script = [
  ("read_file", '{"path": "notes.txt"}'),
  ("http_get", '{"url": "http://127.0.0.1:8000/"}'),
]


def stand_in_model(messages):
  index = len([m for m in messages if m["role"] == "tool"])
  if index < len(script):
      name, arguments = script[index]
      return {
          "role": "assistant",
          "content": None,
          "tool_calls": [
              {
                  "id": f"call_{index + 1}",
                  "type": "function",
                  "function": {"name": name, "arguments": arguments},
              }
          ],
      }
  results = [json.loads(message["content"]) for message in messages if message["role"] == "tool"]
  print("model sees:", [(item["tool"], item["ok"]) for item in results])
  return {"role": "assistant", "content": "讀不到 notes.txt，改用 http_get 拿到 200。"}


agent.call_model = stand_in_model
agent.run("先讀 notes.txt；讀不到就抓本機的首頁。")