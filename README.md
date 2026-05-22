# Flint 热点话题追踪技能 (flint-hot-topic-tracker-skill)

多平台热点话题自动抓取与分析工具，支持微博热搜、今日头条热点、百度指数上升词的聚合分析。

## 功能特性
- ✅ 多平台热点抓取（微博、今日头条、百度指数）Top20
- ✅ 自动话题分类（科技、娱乐、社会、财经、体育、国际等）
- ✅ 热度趋势计算与变化分析
- ✅ 结构化 JSON 输出
- ✅ 高可用设计：空数据兜底、频率限制重试、多编码兼容

## 安装方法

### 方式一：手动部署到 Hermes 技能目录
1. 克隆本仓库到本地：
```bash
git clone https://github.com/your-username/flint-hot-topic-tracker-skill.git
```

2. 复制到 Hermes 技能目录：
```bash
cp -r flint-hot-topic-tracker-skill ~/.hermes/skills/
```

### 方式二：使用 skill_manage 命令注册
```bash
# 创建技能
hermes skill create --path ./flint-hot-topic-tracker-skill

# 或者从远程仓库导入
hermes skill install https://github.com/your-username/flint-hot-topic-tracker-skill.git
```

## API Key 配置
1. 在项目根目录创建 `.env` 文件：
```bash
cp .env.example .env
```

2. 编辑 `.env` 文件，填入各平台的 API 密钥：
```env
# 微博开放平台 API 密钥
WEIBO_API_KEY=your_weibo_api_key_here
# 今日头条开放平台 API 密钥
TOUTIAO_API_KEY=your_toutiao_api_key_here
# 百度指数 API 密钥
BAIDU_INDEX_API_KEY=your_baidu_index_api_key_here

# 请求配置
REQUEST_TIMEOUT=10
MAX_RETRIES=3
RETRY_DELAY=2
```

## 验证安装
运行以下命令验证技能是否正确加载：
```bash
# 在 Hermes 环境中执行
skill_view(name="flint-hot-topic-tracker-skill")
```

如果返回技能的详细说明文档，说明安装成功。

## 手动运行脚本验证
```bash
# 安装依赖
pip install -r requirements.txt

# 运行抓取脚本
python scripts/fetch_hot_topics.py --output ./test_output.json
```

如果生成了 `test_output.json` 文件且包含三个平台的热点数据，说明功能正常。

## 项目结构
```
flint-hot-topic-tracker-skill/
├── SKILL.md          # Hermes 技能入口定义
├── README.md         # 项目说明文档
├── .gitignore        # Git 忽略配置
├── .env.example      # 环境变量示例
├── requirements.txt  # Python 依赖
├── references/       # API 文档与数据结构定义
│   ├── weibo_api.md
│   ├── toutiao_api.md
│   └── baidu_index_api.md
└── scripts/          # 抓取与分析脚本
    ├── fetch_hot_topics.py
    ├── classify_topic.py
    └── trend_analysis.py
```
