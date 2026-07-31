# API Key 配置说明 / Key Setup Guide

本技能包**不需要任何 key 即可使用**（基于免费无 key 数据源 + 用户提供的资料）。以下 key 全部是**可选增强项**，用于扩展宏观、美股、全球市场数据能力。

## 原则

1. **所有 key 只通过环境变量注入**，绝不写进代码、配置文件或对话历史。
2. **缺 key 必须优雅降级**：跳过对应连接器 → 记录 dataGap → 降低置信度，而不是让整个研究失败。
3. `.env` 文件必须加入 `.gitignore`（本仓库已配置），只提交 `.env.example`。

## 可选 Key 清单

| 环境变量 | 服务 | 用途 | 免费额度 | 申请地址 |
| --- | --- | --- | --- | --- |
| `FRED_API_KEY` | FRED（美联储圣路易斯分行） | 美国宏观：利率、CPI、就业 | 免费 | https://fred.stlouisfed.org/docs/api/api_key.html |
| `ALPHA_VANTAGE_API_KEY` | Alpha Vantage | 全球指数、外汇、加密货币 | 免费（每日限次） | https://www.alphavantage.co/support/#api-key |
| `TWELVE_DATA_API_KEY` | Twelve Data | 全球行情、外汇、技术指标 | 免费（每分钟限次） | https://twelvedata.com/pricing |
| `TUSHARE_TOKEN` | Tushare Pro | A 股日线、估值、财务（积分制） | 免费注册（积分限接口） | https://tushare.pro/register |
| `FINNHUB_API_KEY` | Finnhub | 美股报价、新闻、基本面 | 免费 | https://finnhub.io/register |
| `OPENFIGI_API_KEY` | OpenFIGI（彭博开放） | 证券代码 ↔ FIGI 映射 | 免费（有 UA 限流） | https://www.openfigi.com/api |
| `FIRECRAWL_API_KEY` | Firecrawl | 网页 → Markdown 证据抓取 | 免费（限量） | https://www.firecrawl.dev/ |
| `IWENCAI_API_KEY` | 同花顺 i问财（如使用） | 自然语言选股/研报语义搜索 | 视服务而定 | 同花顺开放平台 |

## 非 Key 类必配项

| 环境变量 | 用途 | 示例 |
| --- | --- | --- |
| `SEC_USER_AGENT` | SEC EDGAR 要求自报身份的 User-Agent（不是密钥，但没有它会被拒绝访问） | `personal research your-email@example.com` |
| `FIRECRAWL_BASE_URL` | Firecrawl 自建/代理端点（可选） | `https://api.firecrawl.dev/v1` |

## 无需任何 Key 的免费数据源

以下数据源零鉴权即可使用，覆盖 A 股大部分场景：

- **腾讯行情 API**（`qt.gtimg.cn`）：实时价、PE/PB、市值、换手 —— 不封 IP
- **通达信 mootdx**：K 线、五档、逐笔、财务快照 —— 不封 IP
- **新浪财经**：三大报表、K 线
- **巨潮资讯 CNINFO / 上交所 / 深交所**：公告全文与 PDF（A 股披露主源）
- **SEC EDGAR**：美股 filing + XBRL company facts（只需 UA）
- **AKShare / yfinance / baostock**：开源连接器级回退

## 配置方法

### 方式一：.env 文件（推荐）

```bash
cp .env.example .env
# 编辑 .env 填入你申请到的 key，然后由你的运行环境加载
```

### 方式二：环境变量

```bash
# macOS / Linux
export FRED_API_KEY="your-key-here"

# Windows PowerShell
$env:FRED_API_KEY="your-key-here"

# Windows 永久设置
setx FRED_API_KEY "your-key-here"
```

## 安全检查清单（上传/分享前必做）

- [ ] `.env` 未被提交（`git status` 确认；本仓库 `.gitignore` 已包含）
- [ ] 代码与文档中搜索不到真实 key：`git grep -iE "(api_key|token|secret)\s*[:=]\s*['\"][A-Za-z0-9]{16,}"`
- [ ] 对话记录/截图中未泄露 key
- [ ] 已泄露的 key 立即在服务商后台吊销重发
