# -*- coding: utf-8 -*-
"""
DeepSeek 直连版 coze_client.py
用法：用本文件替换 Douyin-sixinjiaoben 仓库里的 coze_client.py（覆盖同名文件），
类名和函数签名与原版一致，仓库其他代码不用改。

配置方法（在程序菜单「Coze API 设置」里填）：
  - Coze 令牌  -> 填你的 DeepSeek API Key（sk- 开头，platform.deepseek.com 申请）
  - 机器人 ID  -> 填模型名：deepseek-v4-flash（快、便宜）或 deepseek-v4-pro（更强）
  不填机器人 ID 则默认用 deepseek-v4-flash

独立测试：python coze_client.py
"""
import json
import random

import requests

DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"
DEFAULT_MODEL = "deepseek-v4-flash"

CLIENT_TAG = "deepseek-direct-1.0"


class CozeClient:
    """与原 CozeClient 同名的 DeepSeek 客户端（drop-in 替换）"""

    def __init__(self, token, bot_id, debug_mode=False):
        self.api_key = (token or "").strip()
        self.model = (bot_id or "").strip() or DEFAULT_MODEL
        self.debug_mode = debug_mode
        if self.debug_mode:
            print(f"CozeClient(DeepSeek直连) 已初始化 (model={self.model}, tag={CLIENT_TAG})")

    def _log(self, *args):
        if self.debug_mode:
            print(*args)

    def get_response(self, user_message, system_prompt):
        self._log(f"\nDeepSeek get_response 调用 (model={self.model})...")
        self._log(f"  用户消息: {user_message}")
        self._log(f"  系统提示词: {(system_prompt or '')[:70]}...")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_message})

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "temperature": 1.2,      # 高一点，让每条评论/回复不一样
            "max_tokens": 200,       # 短回复够用，省 token
            "thinking": {"type": "disabled"},   # 关闭思考模式，响应快、成本低
        }

        self._log("===== DeepSeek API 请求 =====")
        self._log("URL:", DEEPSEEK_URL)
        self._log("Payload:", json.dumps(payload, ensure_ascii=False))

        try:
            resp = requests.post(DEEPSEEK_URL, headers=headers, json=payload, timeout=60)
            resp.raise_for_status()
            data = resp.json()

            content = ""
            if data.get("choices"):
                message = data["choices"][0].get("message", {})
                content = (message.get("content") or "").strip()

            if not content:
                self._log("  警告: 响应里没有内容 ->", json.dumps(data, ensure_ascii=False)[:300])
                return "AI回复获取失败 (空响应)"

            usage = data.get("usage", {})
            self._log(f"  DeepSeek 回复: {content}")
            self._log(f"  tokens: 输入{usage.get('prompt_tokens')} 输出{usage.get('completion_tokens')}")
            return content

        except requests.exceptions.HTTPError as e_http:
            code = e_http.response.status_code if e_http.response is not None else "?"
            detail = e_http.response.text[:200] if e_http.response is not None else ""
            self._log("DeepSeek HTTP Error:", code, detail)
            if code == 401:
                return "AI回复获取失败 (401: API Key 不对，检查「Coze令牌」处填的 sk- 密钥)"
            if code == 402:
                return "AI回复获取失败 (402: DeepSeek 账户余额不足，去 platform.deepseek.com 充值)"
            if code == 404:
                return f"AI回复获取失败 (404: 模型名 {self.model} 不存在，检查「机器人ID」处填的模型名)"
            return f"AI回复获取失败 (HTTP {code})"
        except requests.exceptions.RequestException as e_req:
            self._log("DeepSeek Request Failed:", e_req)
            return f"AI回复获取失败 (网络问题: {type(e_req).__name__})"
        except Exception as e_generic:
            self._log("DeepSeek 未知错误:", e_generic)
            return "AI回复获取失败 (未知客户端错误)"


if __name__ == "__main__":
    # 命令行自测：python coze_client.py
    # 先把下面两个值填上，或直接在程序菜单里配置后在程序里测
    KEY = input("输入 DeepSeek API Key (sk-...): ").strip()
    MODEL = input("输入模型名 (回车默认 deepseek-v4-flash): ").strip() or DEFAULT_MODEL
    client = CozeClient(KEY, MODEL, debug_mode=True)
    print("AI 回复:", client.get_response("打个招呼，随便聊两句", "你是一个热情的短视频博主，回复口语化，不超过30个字"))
