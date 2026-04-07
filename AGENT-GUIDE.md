# AGENT-GUIDE.md

本文档是写给 AI agent 的部署和使用指南，不是写给人类读者的。
读完本文档后，你应当能够完全自主地完成安装、配置和使用，无需人工干预。

---

## 仓库结构

```
skills/
├── md2wechat/                        # 核心技能：Markdown → 公众号 HTML
│   ├── SKILL.md                      # 技能定义（Claude Code skill 格式）
│   ├── manifest.json                 # 版本和平台信息
│   ├── scripts/run.sh                # API 模式入口脚本（Tier 2）
│   └── references/                   # 参考资料（必读）
│       ├── themes.md                 # 主题总览和选择指南
│       ├── html-guide.md             # 微信 HTML/CSS 约束规范
│       ├── design-principles.md      # 设计原则
│       ├── image-syntax.md           # 图片语法说明
│       ├── writing-guide.md          # 写作风格指南
│       ├── humanizer.md              # 文风人性化指南
│       ├── template-creation-guide.md
│       ├── wechat-api.md             # 微信公众号 API 说明（Tier 2 用）
│       ├── troubleshooting.md        # 常见问题排查
│       └── theme-configs/            # 主题 CSS 数值配置（共 6 套）
│           ├── clean-minimal.json    # 默认主题
│           ├── brand-accent.json
│           ├── editorial-minimal.json
│           ├── night-ink.json
│           ├── tech-slate.json
│           └── warm-humanist.json
└── wechat-article-extractor/         # 辅助技能：搜索/下载公众号文章
    ├── SKILL.md
    ├── package.json
    └── scripts/
        ├── extract.js                # 下载文章（URL → Markdown）
        ├── sogou_search.py           # 搜索文章（搜狗微信）
        └── errors.js                 # 错误定义
```

---

## 安装步骤

按顺序执行以下命令。每一步完成后继续下一步，遇到错误立即停止并报告。

**Step 1: 复制技能目录到 Claude skills 目录**

```bash
cp -r skills/md2wechat ~/.claude/skills/md2wechat
cp -r skills/wechat-article-extractor ~/.claude/skills/wechat-article-extractor
```

**Step 2: 安装 wechat-article-extractor 的 Node.js 依赖**

```bash
cd ~/.claude/skills/wechat-article-extractor && npm install
```

**Step 3: 安装 Python 工具（搜索功能需要）**

```bash
uv tool install wechat-article-to-markdown
```

**Step 4: 验证安装**

```bash
ls ~/.claude/skills/md2wechat/SKILL.md && echo "md2wechat OK"
ls ~/.claude/skills/wechat-article-extractor/SKILL.md && echo "extractor OK"
```

两行均输出 OK 则安装成功。

---

## 环境变量配置

基础排版功能（Tier 1）不需要任何配置，开箱即用。

以下为可选配置，仅在需要高级功能时设置：

| 功能 | 所需配置 | 配置位置 |
|------|----------|----------|
| 上传草稿到公众号后台 | `WECHAT_APPID` + `WECHAT_SECRET` | `~/.claude/settings.json` 或项目 `.env` |
| AI 配图 | 无需额外 Key | 使用 Nano Banana Pro（Gemini Image）或 Pexels |

---

## md2wechat 使用说明

### 架构：两层模式

**Tier 1（默认，无需工具）**

流程：AI 读取 theme JSON → 生成带内联样式的 HTML → 用户复制粘贴到微信公众号编辑器

适用场景：99% 的排版需求。不依赖任何外部工具或 API。

**Tier 2（可选，需配置 API）**

流程：通过 `scripts/run.sh` 调用微信 API → 自动上传图片到微信 CDN → 创建草稿

适用场景：批量处理、需要自动上传图片时。需要 `WECHAT_APPID` 和 `WECHAT_SECRET`。

### 执行前必读文件

在生成任何 HTML 前，必须先读取以下文件，不得跳过：

1. `~/.claude/skills/md2wechat/references/theme-configs/{theme}.json` — 获取精确 CSS 数值
2. `~/.claude/skills/md2wechat/references/html-guide.md` — 确认微信 HTML 约束
3. `~/.claude/skills/md2wechat/SKILL.md` — 确认完整操作流程

### 主题选择

共 6 套主题，默认使用 `clean-minimal`：

| 主题名 | 适用场景 |
|--------|----------|
| `clean-minimal` | 通用，简洁现代（默认） |
| `brand-accent` | 品牌感强，有强调色 |
| `editorial-minimal` | 媒体/深度文章风格 |
| `night-ink` | 深色主题 |
| `tech-slate` | 科技/产品内容 |
| `warm-humanist` | 温暖、人文、生活化内容 |

如用户未指定主题，使用 `clean-minimal`。

主题的所有 CSS 数值（字号、行高、颜色、间距等）必须来自对应的 theme JSON 文件，不得自行估算或自由发挥。

### 微信 HTML 硬性约束

以下约束来自微信编辑器本身的限制，违反会导致样式失效：

- 只支持内联 CSS（`style="..."` 属性），不支持 `<style>` 标签
- 不支持 `flexbox`、`grid`、CSS 变量（`var(--...)`）
- 不支持任何 JavaScript
- 所有 `<p>` 标签必须显式声明 `color` 属性，否则颜色可能失效
- 图片 `src` 必须是微信 CDN 的 URL；Tier 1 模式下图片需用户手动替换，或使用占位符并注明

---

## wechat-article-extractor 使用说明

### 两个功能

**功能 1：搜索文章**

通过搜狗微信搜索指定公众号或关键词的文章列表。

入口：`~/.claude/skills/wechat-article-extractor/scripts/sogou_search.py`

**功能 2：下载文章**

输入公众号文章 URL，输出 Markdown 格式内容。

入口：`~/.claude/skills/wechat-article-extractor/scripts/extract.js`

### 使用限制

- 搜狗微信搜索存在反爬限制
- 批量下载必须串行执行，每次请求之间加间隔（建议 3-5 秒）
- 不得并发批量请求，否则会触发封禁

---

## 常见问题

遇到问题，先读 `~/.claude/skills/md2wechat/references/troubleshooting.md`，再行动。
