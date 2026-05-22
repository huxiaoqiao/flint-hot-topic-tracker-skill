---
name: flint-hot-topic-tracker-skill
description: 每日自动抓取微博热搜、今日头条热点、百度指数上升词的 Top20 热点话题，分类输出结构化 JSON 并提供热度趋势分析
version: 1.0.0
author: Flint AI
license: MIT
metadata:
  hermes:
    min_version: "0.8.0"
    entrypoint: scripts/fetch_hot_topics.py
    triggers:
      - cron: "0 9 * * *"
---

# 热点话题追踪技能

## 功能说明
本技能每日定时抓取三大主流平台的热点数据：
1. 微博热搜榜 Top20
2. 今日头条热点榜 Top20
3. 百度指数上升词 Top20

支持：
- 话题自动分类（科技、娱乐、社会、财经、体育、国际等）
- 热度趋势计算与变化分析
- 结构化 JSON 输出
- 空数据兜底、请求频率限制重试、多编码兼容处理

## 使用方法
### 手动运行
```bash
python scripts/fetch_hot_topics.py --output ./hot_topics.json
```

### 定时触发
技能默认配置为每日 9:00 自动运行，输出结果到缓存目录。

## 配置说明
需要在项目根目录的 `.env` 文件中配置相关 API 密钥：
```env
# 微博开放平台 API
WEIBO_API_KEY=your_weibo_api_key
# 今日头条开放平台 API
TOUTIAO_API_KEY=your_toutiao_api_key
# 百度指数 API
BAIDU_INDEX_API_KEY=your_baidu_index_api_key
# 请求配置
REQUEST_TIMEOUT=10
MAX_RETRIES=3
RETRY_DELAY=2
```
