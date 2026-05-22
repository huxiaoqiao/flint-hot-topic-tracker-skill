#!/usr/bin/env python3
import os
import json
import time
import argparse
import requests
import chardet
from dotenv import load_dotenv
from datetime import datetime

# 加载环境变量
load_dotenv()

# 配置
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 10))
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
RETRY_DELAY = int(os.getenv("RETRY_DELAY", 2))

# 分类关键词映射
CATEGORY_KEYWORDS = {
    "科技": ["AI", "人工智能", "芯片", "互联网", "科技", "手机", "数码", "软件", "编程", "云计算", "大数据"],
    "娱乐": ["明星", "电影", "电视剧", "综艺", "音乐", "演唱会", "八卦", "娱乐", "艺人", "网红"],
    "社会": ["社会", "事件", "新闻", "民生", "安全", "事故", "警方", "通报", "天气", "交通"],
    "财经": ["股市", "经济", "金融", "投资", "基金", "银行", "企业", "创业", "房价", "汇率"],
    "体育": ["体育", "足球", "篮球", "奥运", "比赛", "运动员", "世界杯", "NBA", "CBA"],
    "国际": ["国际", "美国", "欧洲", "日本", "韩国", "联合国", "外交", "战争", "贸易"]
}

def detect_encoding(response):
    """检测响应编码，处理编码兼容问题"""
    encoding = chardet.detect(response.content)["encoding"]
    if not encoding:
        encoding = "utf-8"
    try:
        return response.content.decode(encoding)
    except (UnicodeDecodeError, LookupError):
        # 兜底编码
        return response.content.decode("utf-8", errors="replace")

def request_with_retry(url, params=None, headers=None):
    """带重试机制的请求，处理频率限制"""
    for attempt in range(MAX_RETRIES):
        try:
            response = requests.get(url, params=params, headers=headers, timeout=REQUEST_TIMEOUT)
            if response.status_code == 429:
                # 频率限制，等待后重试
                wait_time = RETRY_DELAY * (2 ** attempt)
                print(f"请求频率超限，等待 {wait_time}s 后重试...")
                time.sleep(wait_time)
                continue
            response.raise_for_status()
            return detect_encoding(response)
        except requests.exceptions.RequestException as e:
            if attempt < MAX_RETRIES - 1:
                wait_time = RETRY_DELAY * (2 ** attempt)
                print(f"请求失败: {e}, 第 {attempt+1} 次重试，等待 {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"请求失败，已达最大重试次数: {e}")
                return None
    return None

def classify_topic(title):
    """根据标题关键词分类话题"""
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in title:
                return category
    return "其他"

def fetch_weibo_hot():
    """抓取微博热搜 Top20"""
    print("正在抓取微博热搜...")
    # 优先使用公开接口，无需认证
    url = "https://weibo.com/ajax/side/hotSearch"
    content = request_with_retry(url)
    if not content:
        # 空数据兜底
        print("微博热搜抓取失败，返回兜底数据")
        return []
    try:
        data = json.loads(content)
        hot_list = data.get("data", {}).get("hotsearch", [])[:20]
        result = []
        for item in hot_list:
            title = item.get("word", "")
            hot_value = item.get("hot_value", 0)
            category = classify_topic(title)
            result.append({
                "title": title,
                "hot_value": hot_value,
                "category": category,
                "trend": "up" if item.get("trend", 0) > 0 else "down" if item.get("trend", 0) < 0 else "steady",
                "trend_rate": item.get("trend", 0) / 100 if item.get("trend") else 0,
                "url": f"https://s.weibo.com/weibo?q={title}",
                "platform": "weibo"
            })
        return result
    except json.JSONDecodeError:
        print("微博热搜数据解析失败")
        return []

def fetch_toutiao_hot():
    """抓取今日头条热点 Top20"""
    print("正在抓取今日头条热点...")
    url = "https://www.toutiao.com/hot-event/hot-board/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    content = request_with_retry(url, headers=headers)
    if not content:
        print("今日头条热点抓取失败，返回兜底数据")
        return []
    try:
        # 提取页面中的 JSON 数据
        import re
        json_match = re.search(r"window\.__INITIAL_STATE__=(.*?);</script>", content)
        if not json_match:
            return []
        data = json.loads(json_match.group(1))
        hot_list = data.get("data", [])[:20]
        result = []
        for item in hot_list:
            title = item.get("Title", "")
            hot_value = item.get("HotValue", 0)
            category = classify_topic(title)
            result.append({
                "title": title,
                "hot_value": hot_value,
                "category": category,
                "trend": "up" if item.get("Trend", 0) > 0 else "down" if item.get("Trend", 0) < 0 else "steady",
                "trend_rate": item.get("Trend", 0) / 100 if item.get("Trend") else 0,
                "url": item.get("Url", f"https://www.toutiao.com/search/?keyword={title}"),
                "platform": "toutiao"
            })
        return result
    except (json.JSONDecodeError, AttributeError):
        print("今日头条数据解析失败")
        return []

def fetch_baidu_rising():
    """抓取百度指数上升词 Top20"""
    print("正在抓取百度指数上升词...")
    url = "https://top.baidu.com/board?tab=realtime"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    content = request_with_retry(url, headers=headers)
    if not content:
        print("百度指数上升词抓取失败，返回兜底数据")
        return []
    try:
        import re
        json_match = re.search(r"window\.__INITIAL_STATE__=(.*?);</script>", content)
        if not json_match:
            return []
        data = json.loads(json_match.group(1))
        cards = data.get("cards", [])
        if not cards:
            return []
        hot_list = cards[0].get("content", [])[:20]
        result = []
        for item in hot_list:
            title = item.get("word", "")
            hot_value = item.get("hotScore", 0)
            category = classify_topic(title)
            result.append({
                "title": title,
                "hot_value": hot_value,
                "category": category,
                "trend": "up" if item.get("rise", 0) > 0 else "down" if item.get("rise", 0) < 0 else "steady",
                "trend_rate": item.get("rise", 0) / 100 if item.get("rise") else 0,
                "url": item.get("url", f"https://www.baidu.com/s?wd={title}"),
                "platform": "baidu"
            })
        return result
    except (json.JSONDecodeError, AttributeError, IndexError):
        print("百度指数数据解析失败")
        return []

def analyze_trend(all_data):
    """分析热度趋势"""
    rising_count = 0
    falling_count = 0
    steady_count = 0
    total_score = 0
    top_rising = []
    categories = {}

    for item in all_data:
        total_score += item.get("hot_value", 0)
        trend = item.get("trend", "steady")
        if trend == "up":
            rising_count += 1
            top_rising.append(item)
        elif trend == "down":
            falling_count += 1
        else:
            steady_count += 1
        
        category = item.get("category", "其他")
        categories[category] = categories.get(category, 0) + 1

    # 按上升率排序，取Top5
    top_rising.sort(key=lambda x: x.get("trend_rate", 0), reverse=True)
    top_rising = top_rising[:5]

    return {
        "overall_hot_score": total_score,
        "rising_count": rising_count,
        "falling_count": falling_count,
        "steady_count": steady_count,
        "top_rising": top_rising,
        "categories": categories
    }

def main():
    parser = argparse.ArgumentParser(description="抓取多平台热点话题")
    parser.add_argument("--output", required=True, help="输出JSON文件路径")
    args = parser.parse_args()

    # 抓取各平台数据
    weibo_data = fetch_weibo_hot()
    toutiao_data = fetch_toutiao_hot()
    baidu_data = fetch_baidu_rising()

    all_data = weibo_data + toutiao_data + baidu_data
    trend_analysis = analyze_trend(all_data)

    # 构建输出结构
    output = {
        "fetch_time": datetime.now().isoformat(timespec="seconds"),
        "platforms": {
            "weibo": {
                "name": "微博热搜",
                "total": len(weibo_data),
                "data": weibo_data
            },
            "toutiao": {
                "name": "今日头条热点",
                "total": len(toutiao_data),
                "data": toutiao_data
            },
            "baidu": {
                "name": "百度指数上升词",
                "total": len(baidu_data),
                "data": baidu_data
            }
        },
        "categories": trend_analysis["categories"],
        "trend_analysis": {
            "overall_hot_score": trend_analysis["overall_hot_score"],
            "rising_count": trend_analysis["rising_count"],
            "falling_count": trend_analysis["falling_count"],
            "steady_count": trend_analysis["steady_count"],
            "top_rising": trend_analysis["top_rising"]
        }
    }

    # 写入文件
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print(f"热点数据已保存到 {args.output}")
    print(f"共抓取数据: 微博{len(weibo_data)}条, 今日头条{len(toutiao_data)}条, 百度{len(baidu_data)}条")

if __name__ == "__main__":
    main()
