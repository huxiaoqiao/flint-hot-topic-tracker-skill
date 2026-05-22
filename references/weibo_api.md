# 微博热搜 API 对接文档

## 接口地址
- 开放平台接口：`https://api.weibo.com/2/search/top.json`
- 公开无认证接口（备用）：`https://weibo.com/ajax/side/hotSearch`

## 请求参数
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| access_token | string | 是 | 微博开放平台 API 访问令牌 |
| count | int | 否 | 返回数量，默认20 |

## 返回数据结构
```json
{
  "data": {
    "hotsearch": [
      {
        "word": "话题名称",
        "hot_value": 123456,
        "label": "分类标签",
        "trend": "up/down/same"
      }
    ]
  }
}
```

## 频率限制
- 认证接口：100次/小时
- 公开接口：60次/小时

## 错误处理
- 401: Access Token 无效
- 429: 请求频率超限，需要重试
- 5xx: 服务端错误，指数退避重试
