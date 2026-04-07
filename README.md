# wechat-workflow

微信公众号文章 AI 工作流工具包：从 Markdown 到高端排版的公众号 HTML，一句话触发，复制粘贴即可发布。

---

## 为什么用这个

手动排版公众号费时，格式限制又多——微信编辑器只支持内联 CSS，不支持 `<style>`、flexbox、CSS 变量，稍有不慎样式就乱。

这套工具让 Claude Code / OpenClaw 直接接管排版工作：读取 Markdown，套用精心设计的主题配置，输出符合微信规范的内联样式 HTML，复制粘贴进编辑器即可发布。默认零配置，无需任何 API 密钥就能使用。

---

## 主题预览

| editorial-minimal | warm-humanist | tech-slate |
|:-----------------:|:-------------:|:----------:|
| ![](docs/previews/editorial-minimal.png) | ![](docs/previews/warm-humanist.png) | ![](docs/previews/tech-slate.png) |
| 极简大气 · 深度思考 / 商业分析 | 暖棕人文 · 生活随笔 / 读书笔记 | 冷静石板蓝 · 技术文章 / AI 分析 |

| brand-accent | night-ink | clean-minimal |
|:------------:|:---------:|:-------------:|
| ![](docs/previews/brand-accent.png) | ![](docs/previews/night-ink.png) | （默认主题） |
| 品牌色贯穿 · 品牌宣传 / 企业通讯 | 墨夜深色 · 编程 / 创作者内容 | 纯净极简 · 零装饰 · 通用 |

---

## 包含的工具

### md2wechat（核心）

Markdown 转公众号排版 HTML。

- 直接生成内联样式 HTML，无需安装任何依赖
- 6 套主题，默认使用 `clean-minimal`
- 可选：配置 WECHAT_APPID 后支持直接上传草稿到公众号后台

### wechat-article-extractor（调研辅助）

搜索和下载微信公众号文章。

- 通过搜狗微信搜索，返回文章列表
- 下载公众号文章并转为本地 Markdown（含图片）
- 调研、竞品分析、参考选题时常用

---

## 快速开始

**前提：已安装 Claude Code 或 OpenClaw。**

### 方式一：让 AI 自动部署（推荐）

```bash
git clone https://github.com/wangjialiang678/wechat-workflow.git
cd wechat-workflow
# 打开 Claude Code，对 AI 说：
# "读一下 AGENT-GUIDE.md，帮我安装公众号排版工具"
```

AI 会读取 `AGENT-GUIDE.md`，自动将 skills 复制到正确位置并完成配置。

### 方式二：手动安装

```bash
git clone https://github.com/wangjialiang678/wechat-workflow.git
cd wechat-workflow

# 复制 skills 到 Claude Code skills 目录
cp -r skills/md2wechat ~/.claude/skills/
cp -r skills/wechat-article-extractor ~/.claude/skills/
```

---

## 使用方式

安装完成后，直接用自然语言告诉 AI：

```
把 article.md 转成公众号格式
```

```
用墨夜主题排版这篇文章
```

```
把这个 Markdown 转成公众号 HTML，用 tech-slate 主题
```

```
搜索最近关于 AI Agent 的公众号文章
```

```
下载这篇公众号文章：https://mp.weixin.qq.com/s/...
```

AI 会输出一个 `.html` 文件，打开后全选复制，粘贴到微信公众号编辑器即可。

---

## 配置说明

**基础功能（排版、生成 HTML）：零配置，开箱即用。**

可选配置项（上传草稿到公众号后台）：

```bash
export WECHAT_APPID=your_appid
export WECHAT_SECRET=your_secret
```

配置后可对 AI 说"把文章上传为草稿"，AI 会通过微信 API 直接推送到公众号草稿箱。

---

## 文档索引

| 文档 | 说明 |
|------|------|
| `docs/design/公众号排版工作流.md` | 工作流整体设计与决策逻辑 |
| `docs/design/排版设计原则.md` | 主题设计规范与 CSS 约束说明 |
| `docs/design/模板创建指南.md` | 如何创建新主题 |
| `docs/research/主流排版工具高端设计调研.md` | 竞品与设计趋势调研 |
| `docs/research/移动端排版最佳实践调研.md` | 微信移动端排版参数依据 |
| `docs/tests/test-templates.py` | Playwright 模板截图测试脚本 |

---

## License

MIT
