# 抖音自动评论 + 粉丝私信关怀助手

给抖音电子DIY博主用的本地小工具，浏览器自动化（Edge），AI 内容由 DeepSeek 生成。

## 功能

1. **账户/视频搜索评论**：按关键词搜别人的视频，自动评论引流（支持 AI 生成评论、跳过前排大博主、评论去重）
2. **私信自动回复**：监控收到的私信，AI 自动回复
3. **关键词搜索自动评论（推荐）**：见 1
4. **粉丝私信关怀（推荐）**：打开我的关注列表（关注的人全是互关的），逐个自动发个性化问候私信——天气关怀 / 讲笑话 / 朋友式寒暄 / 闲聊日常 四种风格随机轮换，间隔 20~120 秒随机，发送结果记录在 `dm_log.txt`

## 目录结构

```
douyin_sixin/
├── main.py                  # 程序入口（菜单）
├── douyin/                  # 核心代码
│   ├── douyin.py            # 主要逻辑（评论、私信、天气、AI生成）
│   ├── load/load.py         # 关键词配置读取
│   ├── operation/           # 评论操作
│   └── utils/coze_client.py # DeepSeek 接口封装
├── driver/msedgedriver.exe  # Edge 浏览器驱动（已带，与Edge 155版本匹配）
├── 启动助手.bat              # 双击启动
├── douyin.text              # 视频链接列表（老功能用）
├── match_video.text         # 搜索关键词列表（每行一个，如 esp32）
├── match_comment.text       # 每个关键词的评论风格（[AI]开头走AI生成）
├── requirements.txt         # Python 依赖清单
├── edge_profile/            # Edge 登录数据（首次运行自动生成，不用管）
└── dm_log.txt               # 私信发送记录（自动生成）
```

## 换新电脑部署（5 步）

1. **装 Python**：去 python.org 下载 Python 3.10 以上，安装时**务必勾选 "Add Python to PATH"**
2. **装依赖**：把整个 `douyin_sixin` 文件夹拷到新电脑（或 git clone），在该文件夹里打开命令行，执行：
   ```
   pip install -r requirements.txt
   ```
3. **双击 `启动助手.bat`**，第一次会自动弹出 Edge 浏览器
4. **扫码登录抖音**（新电脑没有登录数据，登录一次后记在 `edge_profile/` 里，以后不用再登）
5. 菜单里选功能即可

> 如果双击 bat 闪退：命令行里手动执行 `python main.py` 看报错，多半是第 1、2 步没做好。

## 配置说明

- **搜索关键词**：改 `match_video.text`，每行一个（esp32、stm32、电子diy 等，大小写都能匹配）
- **评论风格**：改 `match_comment.text`，格式 `关键词>[AI]想让AI怎么聊`；不带 [AI] 就按后面文字原文评论
- **DeepSeek 密钥**：写在 `douyin/douyin.py` 顶部的 `coze_token`，模型名在 `coze_bot_id`（当前 deepseek-v4-flash）。**⚠️ 密钥在代码里，仓库必须设为 Private**
- **私信条数**：菜单里输入，首次建议 3 以内试水

## 注意事项（风控）

- 私信间隔固定 **20~120 秒随机**，不要改小，私信是抖音风控最严的功能
- 评论/私信出现验证码或滑块时，程序会等你约 30 秒手动处理
- 只给互关好友发私信；程序会自动确认对方主页有「发消息」按钮才发
- 弹幕监控类需求（直播礼物控电机）在另一个项目 `D:\workspace\直播间人`

## 常见问题

| 现象 | 处理 |
|---|---|
| 评论一直"未确认" | 第一次评论可能触发手机验证码，手动发一两条后就正常 |
| 私信"没找到发消息按钮" | 对方不是互关好友，正常跳过 |
| Edge 版本升级后报驱动错 | 下载对应版本 msedgedriver 替换 `driver/msedgedriver.exe`（npmmirror 有镜像） |
| 关注列表抓不到人 | 跑 `debug_dm_list.bat`，把黑窗口和生成的 html 发给维护者修 |
