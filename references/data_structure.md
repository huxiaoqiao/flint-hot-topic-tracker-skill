# 输出数据结构定义

## 总结构
```json
{
  "fetch_time": "2026-05-22T15:00:00+08:00",
  "platforms": {
    "weibo": {
      "name": "微博热搜",
      "total": 20,
      "data": [/* 单条热点结构 */]
    },
    "toutiao": {
      "name": "今日头条热点",
      "total": 20,
      "data": [/* 单条热点结构 */]
    },
    "baidu": {
      "name": "百度指数上升词",
      "total": 20,
      "data": [/* 单条热点结构 */]
    }
  },
  "categories": {
    "科技": 12,
    "娱乐": 18,
    "社会": 15,
    "财经": 8,
    "体育": 7,
    "国际": 10
  },
  "trend_analysis": {
    "overall_hot_score": 876543,
    "rising_count": 32,
    "falling_count": 18,
    "steady_count": 10,
    "top_rising": [/* 上升最快的Top5话题 */]
  }
}
```

## 单条热点结构
```json
{
  "title": "话题标题",
  "hot_value": 123456,
  "category": "分类",
  "trend": "up/down/steady",
  "trend_rate": 0.23, // 热度变化率
  "url": "话题链接",
  "platform": "来源平台"
}
```
