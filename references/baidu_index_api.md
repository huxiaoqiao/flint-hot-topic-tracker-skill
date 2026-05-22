# 百度指数上升词 API 对接文档

## 接口地址
- 开放平台接口：`https://api.baidu.com/index/v1/rising/words`
- 公开接口（备用）：`https://top.baidu.com/board?tab=realtime`

## 请求参数
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| access_token | string | 是 | 百度智能云 API 访问令牌 |
| count | int | 否 | 返回数量，默认20 |
| days | int | 否 | 统计周期，默认7天 |

## 返回数据结构
```json
{
  "data": {
    "words": [
      {
        "keyword": "上升词",
        "index": 456789,
        "rise_rate": 0.35, // 上升率
        "category": "行业分类"
      }
    ]
  }
}
```

## 频率限制
- 认证接口：50次/天
- 公开接口：20次/小时

## 错误处理
- 400: 参数错误
- 401: 认证失败
- 429: 超过频率限制
