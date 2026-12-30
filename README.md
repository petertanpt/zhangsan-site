# 张三 · 个人主页（演示版）

一个**纯静态**的个人主页：一个 HTML 文件、一张图都不用额外依赖，手机和电脑都能正常看。
内容全部是占位文字，等张三本人提供真实资料后，按下面「怎么改」一节替换即可。

- 演示地址：https://zhangsan.69-62-108-115.sslip.io/
- 代码仓库：https://github.com/petertanpt/zhangsan-site
- 页面截图：见 `screenshots/` 目录

---

## 一、站点结构

```
zhangsan-site/
├── index.html            # 整站（文字、样式、脚本都在这一个文件里）
├── assets/
│   ├── favicon.svg       # 浏览器标签页小图标
│   ├── apple-touch-icon.png
│   └── og-cover.png      # 分享到微信/社交平台时的封面图
├── robots.txt            # 搜索引擎抓取规则
├── sitemap.xml           # 站点地图（SEO）
├── screenshots/          # 桌面 / 手机 / 英文版截图
└── tools/
    ├── make-assets.py    # 重新生成封面图与图标
    └── shoot.js          # 重新生成页面截图
```

五个板块在同一个页面里，用顶部导航跳转：首页 → 关于我 → AI 探索 → 合作交流 → 联系我。

---

## 二、怎么改（不需要懂代码）

所有可改的地方在 `index.html` 里都有中文注释，搜关键词就能找到。

### 1. 改文字

直接改标签中间的中文即可，例如：

```html
<p class="lead">你好，我是张三。欢迎来到这里……</p>
```

注意：每个文字元素另外有一个 `data-en="..."` 属性，那是**英文版译文**。改中文时，建议把 `data-en` 一起改掉，否则点右上角「EN」时会露出旧内容。

### 2. 换照片

首页右侧目前是「形象照占位」卡片（渐变底 + 一个「张」字）。拿到本人照片后：

1. 把照片命名为 `portrait.jpg`，放进 `assets/` 目录；
2. 在 `index.html` 里搜索 `<!-- 形象照占位`，把整个 `<div class="portrait">…</div>` 换成：

```html
<div class="portrait" style="padding:0">
  <img src="assets/portrait.jpg" alt="张三" style="width:100%;height:100%;object-fit:cover">
</div>
```

建议用竖版照片（宽高比 4:5），文件不要超过 500KB（可用 [squoosh.app](https://squoosh.app) 压缩）。

想加微信二维码，把二维码图片放进 `assets/`（如 `wechat-qr.png`），把联系区里的 `<div class="qr-box">…</div>` 换成
`<img src="assets/wechat-qr.png" alt="微信二维码" style="width:104px;height:104px;border-radius:12px">`。

### 3. 增加一个新栏目（比如「写作」「项目」）

1. 复制一段现成的板块（比如「合作交流」整段 `<section id="work">…</section>`）；
2. 改 `id`（如 `id="writing"`）、改 `<h2>` 标题和里面的卡片；
3. 在顶部导航里加一行：`<a href="#writing" data-en="Writing">写作</a>`；
4. 顶部编号（01/02/03/04）顺手改成顺序编号即可。

导航高亮和滚动动画是自动的，不用额外配置。

### 4. 改配色 / 字体

`index.html` 顶部 `<style>` 里的 `:root` 一段集中定义了颜色和字体：

```css
--bg: #F7F5F0;      /* 页面底色 */
--head: #2C3660;    /* 标题颜色 */
--accent: #FF5A1F;  /* 主色（按钮、强调） */
--accent-2: #E91E63;/* 辅助色（渐变另一端） */
```

改这几个值，整站风格会跟着变。正文使用系统中文字体（苹方 / 微软雅黑 / 思源黑体），标题使用系统宋体，**不加载外部字体文件**，所以打开很快。

### 5. 换联系方式

联系区里有三处占位，务必替换成真实的：

| 位置 | 现在的内容 | 说明 |
| --- | --- | --- |
| 邮箱 | `hello@zhangsan.example` | 出现在 `mailto:` 链接和表单里，共 2 处，搜 `zhangsan.example` 全部替换 |
| 微信号 | `zhangsan_wechat` | 搜 `zhangsan_wechat` |
| 回复时间 | 一般 1–2 个工作日内 | 按实际情况改 |

联系表单是纯静态实现：填完点「发送」会打开访客自己的邮件 App，把内容预填好。**不经过任何服务器，也不会保存数据**，所以不需要买服务器或第三方表单服务。以后如果想要「自动收进邮箱/表格」，再换成表单服务即可（届时需要额外配置）。

---

## 三、SEO 已做好的部分

- `<title>`、`<meta description>`、`<meta keywords>`、canonical
- 分享卡片（og / twitter）：标题、描述、1200×630 封面图
- 结构化数据 JSON-LD（`Person`，告诉搜索引擎这是个人主页）
- `robots.txt` + `sitemap.xml`
- 单页单 `<h1>`，板块用 `<h2>`，图片有 `alt`
- 中英文 `hreflang` 预留（`/` 与 `/?lang=en`）
- 语义化标签、移动端 viewport、`prefers-reduced-motion` 适配

买好正式域名后，**搜 `69-62-108-115.sslip.io` 全部替换成新域名**（`index.html`、`robots.txt`、`sitemap.xml` 三处），再提交给 Google Search Console / 百度站长即可。

---

## 四、发布方式

### A. 当前演示环境（自有服务器，已上线）

站点是纯静态文件，改完后一条命令发布：

```bash
./tools/deploy.sh            # 同步 + 修权限 + 重载 nginx + 验证
./tools/deploy.sh --dry-run  # 先看会改动什么
```

nginx 配置要点：`root /var/www/zhangsan-site; index index.html; charset utf-8; gzip on;`（参考服务器上 `/etc/nginx/sites-enabled/` 里同类静态站配置）。

### B. GitHub Pages（免费备用地址，已开通）

仓库 `main` 分支已开启 Pages，备用地址：`https://petertanpt.github.io/zhangsan-site/`（免费、无需域名；首次构建由 GitHub 排队，可能延后生效，国内访问偶尔会慢）。
改完代码 `git push` 后会自动重新发布。**以自有服务器地址为准**，Pages 只作为备份。

### C. 以后买域名

1. 买域名（约 ¥60–80/年，或用已持有的域名开一个子域）；
2. 域名 A 记录指向服务器 IP；
3. 用 certbot 申请免费 HTTPS 证书；
4. 把站内域名替换一遍（见上一节）。

---

## 五、等张三确认资料后要替换的清单

- [ ] 本人形象照（竖版）
- [ ] 一句自我介绍 / 一段个人介绍
- [ ] 真实的人生经历时间线（年份 + 事件）
- [ ] 真实的工作经历（单位、岗位、年限、主要成果）
- [ ] 真实的兴趣爱好
- [ ] AI 学习的时间线（什么时候开始、学了什么、做了什么）
- [ ] 合作方向：保留哪几项、删掉哪几项、措辞怎么改
- [ ] 微信二维码图片、微信号、常用邮箱
- [ ] 是否要加「写作/项目/课程」等新栏目

---

## 六、本地预览

```bash
cd zhangsan-site
python3 -m http.server 8080      # 打开 http://localhost:8080
```

重新生成截图（需要本机 Chrome）：

```bash
node tools/shoot.js
```

重新生成封面图与图标：

```bash
python3 tools/make-assets.py
```

---

## 七、说明

- 页面为演示版本，所有人物经历、时间、联系方式均为**占位内容**，未编造任何真实经历。
- 未购买域名、未使用任何付费素材或付费服务；字体为系统字体，图标为手写 SVG。
- 单文件 < 40KB，无外部依赖，国内打开速度不受海外字体/CDN 影响。
