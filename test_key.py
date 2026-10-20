# -*- coding: utf-8 -*-
"""DeepSeek Key 本地直连测试（绕开一切中间层，结果写入 key_test_result.txt）"""
import requests

KEYS = [
    ("第一次给的(尾号2f90)", "sk-d0154e98d7104b84be3fda3c09062f90"),
    ("第二次给的(尾号3f94)", "sk-d67db40b83754e58a37a7fd7a56f3f94"),
]

URL = "https://api.deepseek.com/chat/completions"

lines = []
for name, key in KEYS:
    try:
        resp = requests.post(
            URL,
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
            json={
                "model": "deepseek-v4-flash",
                "messages": [{"role": "user", "content": "回复两个字：成功"}],
                "max_tokens": 20,
                "thinking": {"type": "disabled"},
            },
            timeout=60,
        )
        info = "HTTP %s" % resp.status_code
        if resp.status_code == 200:
            info += " | AI回复: " + resp.json()["choices"][0]["message"]["content"].strip()
        else:
            info += " | " + resp.text[:200]
    except Exception as e:
        info = "请求异常: %s" % type(e).__name__
    lines.append("[%s] %s" % (name, info))
    print(lines[-1])

with open(r"D:\workspace\douyin_sixin\key_test_result.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n结果已保存到 key_test_result.txt，可以关掉本窗口了")
input("按回车退出...")
