# -*- coding: utf-8 -*-
"""调试工具：打开我的主页→点开"关注"列表弹窗，把真实页面结构存下来分析用（不发任何私信）"""
import os
import re
import time
from collections import Counter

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
options.add_experimental_option("excludeSwitches", ["enable-logging"])
service = Service(executable_path=DRIVER)
d = webdriver.Edge(service=service, options=options)


def save(name, html):
    out = os.path.join(PROJECT, name)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html or "")
    print("已保存:", out, "大小:", len(html or ""))


def report_ids(tag, html):
    ids = []
    for u in re.findall(r"/user/([A-Za-z0-9_\-]{10,})", html or ""):
        if u != "self" and u not in ids:
            ids.append(u)
    print(f"[{tag}] 抠到 {len(ids)} 个用户ID:", ids[:10])
    return ids


print("打开我的主页(带following参数)...")
d.get("https://www.douyin.com/user/self?showTab=following")
time.sleep(8)
save("debug_dm_step1_url.html", d.page_source)
report_ids("step1 仅URL", d.page_source)

print("\n尝试点击主页'关注'数字打开列表(只点元素自己，不点父元素)...")
try:
    n = d.execute_script("""
var sels = ["[data-e2e='user-info-follow']", "span[data-e2e='user-info-follow']", "span[data-e2e='following-count']"];
for (var s = 0; s < sels.length; s++) {
  var els = document.querySelectorAll(sels[s]);
  if (els.length > 0) {
    els[0].click();
    return sels[s] + " x" + els.length;
  }
}
return "none";""")
    print("  点击结果:", n)
except Exception as e:
    print("  点击失败:", e)
time.sleep(5)
save("debug_dm_step2_afterclick.html", d.page_source)
report_ids("step2 点击后", d.page_source)

print("\n扫描页面上可能的弹窗容器:")
try:
    info = d.execute_script("""
var out = [];
var sels = "[role='dialog'],[class*='modal'],[class*='Modal'],[class*='drawer'],[class*='Drawer'],[class*='portal'],[class*='Portal'],[class*='list'],[class*='List']";
var els = document.querySelectorAll(sels);
for (var i = 0; i < els.length; i++) {
  var el = els[i];
  if (el.clientHeight < 150) { continue; }
  out.push({
    tag: el.tagName,
    cls: (el.className || '').toString().substring(0, 100),
    h: el.clientHeight,
    sh: el.scrollHeight,
    hasUser: (el.innerHTML || '').indexOf('/user/') >= 0
  });
}
return out;""")
    for c in (info or [])[:25]:
        print("  <%s> class=%s 高=%s 滚动高=%s 含/user/=%s" % (c["tag"], c["cls"], c["h"], c["sh"], c["hasUser"]))
except Exception as e:
    print("  扫描失败:", e)

print("\n页面上出现的 data-e2e 值（前30种）:")
tags = re.findall(r'data-e2e="([^"]+)"', d.page_source or "")
for k, v in Counter(tags).most_common(30):
    print("  ", k, "x", v)

print("\n完成！把黑窗口全部内容 + debug_dm_step1_url.html + debug_dm_step2_afterclick.html 发我")
d.quit()
input("按回车退出...")
