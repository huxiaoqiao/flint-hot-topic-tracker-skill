# 今日头条热点 API 对接文档

## 接口地址
- 开放平台接口：`https://api.toutiao.com/api/topic/hot/list`
- 公开接口（备用）：`https://www.toutiao.com/hot-event/hot-board/`

## 请求参数
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| api_key | string | 是 | 今日头条开放平台 API 密钥 |
| count | int | 否 | 返回数量，默认20 |

## 返回数据结构
```json
{
  "data": [
    {
      "title": "热点标题",
      "hot_value": 987654,
      "category": "分类",
      "url": "详情链接",
      "trend": 0.12 // 热度变化率，正数上升，负数下降
    }
  ]
}
```

## 频率限制
- 认证接口：200次/天
- 公开接口：30次/小时

## 错误处理
- 403: API Key 无效
- 429: 请求频率超限
- 500: 服务端内部错误
