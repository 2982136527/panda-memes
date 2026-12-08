#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""根据文件名文案为熊猫头龙图打情绪/场景标签，生成 index.json。"""
import json, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
OUT = os.path.join(BASE, "index.json")

# 情绪规则：按顺序匹配，先命中先归类
MOOD_RULES = [
    ("angry", ["滚", "狗屎", "丑", "渣渣", "闭嘴", "掐死", "毙", "废物", "傻逼", "揍", "打你", "一巴掌",
               "烦死", "嘲讽", "别得意", "蠢", "傻", "狗东西", "丑逼", "不准讲话", "屎", "废物", "滚蛋",
               "死", "别伤", "警告", "威胁"]),
    ("happy", ["哈哈", "开心", "笑", "得意", "耶", "牛逼", "点赞", "嗨起来", "厉害了", "佩服", "不得了",
               "美滋滋", "舒服", "快乐", "庆祝"]),
    ("sad",   ["哭", "难过", "委屈", "心碎", "孤独", "单身狗", "伤心", "可怜", "不想努力", "穷", "没钱",
               "钱呢", "阴影", "怀疑人生"]),
    ("thinking", ["？", "什么", "怎么", "疑惑", "凝视", "原来是这样", "不相信", "怀疑", "挠头", "哦？",
                  "鬼信", "消息可靠", "答案", "分析"]),
    ("begging", ["富婆", "想要", "求求", "介绍", "求求你", "喜欢", "想你", "爱你", "撒娇", "脸红", "网恋"]),
    ("leaving", ["告辞", "忙", "溜了", "走了", "下班", "撤退", "告辞"]),
]

SCENE_KEYWORDS = {
    "money": ["钱", "富婆", "搞钱", "工资", "外卖"],
    "work":  ["老板", "上班", "下班", "工作", "群员", "管理"],
    "game":  ["游戏", "王者", "蔡徐坤", "假猪", "超大陆", "深渊"],
    "food":  ["奶茶", "吃", "喝", "减肥"],
    "love":  ["对象", "恋爱", "老公", "老婆", "网恋", "喜欢", "想你"],
}

def parse_caption(name: str) -> str:
    stem = re.sub(r"\.(jpg|jpeg|png|gif)$", "", name, flags=re.I)
    # 去掉前缀 序号_哈希_
    stem = re.sub(r"^\d+_[a-z0-9]+_", "", stem)
    return stem.replace("_", " ").strip()

def classify(caption: str):
    mood = "neutral"
    for m, kws in MOOD_RULES:
        if any(k in caption for k in kws):
            mood = m
            break
    tags = [scene for scene, kws in SCENE_KEYWORDS.items() if any(k in caption for k in kws)]
    return mood, tags

entries = []
stats = {}
for fn in sorted(os.listdir(RAW)):
    ext = os.path.splitext(fn)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".gif"):
        continue
    cap = parse_caption(fn)
    mood, tags = classify(cap)
    entries.append({
        "file": fn,
        "caption": cap,
        "mood": mood,
        "tags": tags,
        "animated": ext == ".gif",
        "size_bytes": os.path.getsize(os.path.join(RAW, fn)),
    })
    stats[mood] = stats.get(mood, 0) + 1

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"count": len(entries), "moods": stats, "entries": entries},
              f, ensure_ascii=False, indent=1)

print("total:", len(entries))
print("moods:", json.dumps(stats, ensure_ascii=False, indent=1))
# 每类挑 2 张样例
for mood in stats:
    samples = [e["file"] for e in entries if e["mood"] == mood][:2]
    print(mood, "->", samples)
