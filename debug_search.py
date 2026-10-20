# -*- coding: utf-8 -*-
"""调试工具：打开抖音搜索页，把网页源码存下来分析选择器用"""
import os
import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

PROJECT = os.path.dirname(os.path.abspath(__file__))
DRIVER = os.path.join(PROJECT, "driver", "msedgedriver.exe")
PROFILE = os.path.join(PROJECT, "edge_profile")

options = Options()
options.add_argument("--user-data-dir=" + PROFILE)
options.add_argument("--no-first-run")
options.add_argument("--no-default-browser-check")
options.add_argument("--start-maximized")
service = Service(executable_path=DRIVER)
d = webdriver.Edge(service=service, options=options)

print("打开搜索页...")
d.get("https://www.douyin.com/search/esp32?type=video")
time.sleep(8)

html = d.page_source
out = os.path.join(PROJECT, "debug_search.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("页面源码已保存:", out, "大小:", len(html))

import re
tags = re.findall(r'data-e2e="([^"]+)"', html)
from collections import Counter
print("页面上出现的 data-e2e 值（前30种）:")
for k, v in Counter(tags).most_common(30):
    print("  ", k, "x", v)

d.quit()
print("完成，可以关掉本窗口")
input("按回车退出...")
