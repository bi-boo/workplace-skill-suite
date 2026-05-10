# 设计原则汇总

从真实项目沉淀。**写代码前必读**。每条都是踩过坑后的结论,不是教条。

---

## 1. 配色语言:暖底页 + 白卡浮起(B 方案)

### 核心层次

| 层 | 底色 | 用途 |
|---|---|---|
| HTML 主页面(body) | `var(--bg-page)` 白 | 整体大背景 |
| 章节容器 / preview 区 | `var(--bg-warm)` 暖米 | 包一组卡片的"分组容器" |
| 卡片本身 | `var(--bg-page)` 白 | 浮在暖底上,靠阴影承载层级 |
| 最外舞台(APP 原型骨架) | `var(--bg-stage)` 深暖米 | 包手机壳的最外底,衬托 phone 浮起 |

**禁止**:卡片白底 + 页面白底,凑不出反差只能加描边——这是 AI slop 的根源。

### 背景层叠规则(关键!)

`--bg-warm` (#FAF7F3) 和 `--bg-stage` (#E8E4DE) 明度只差 ~8%——叠错就反差消失。**强制层级**:

```
bg-stage  (最外/舞台)
  └─ bg-warm  (容器/章节)
      └─ bg-page  (卡片/内容)
```

- ✅ `bg-warm` 上放 `bg-page` 白卡 — 标准浮起
- ✅ `bg-stage` 上放 `bg-warm` 容器 — APP 骨架嵌入式手机壳模式
- ✅ `bg-stage` 上放 `bg-page` 白卡 — 高反差强调
- ❌ `bg-warm` 上放 `bg-warm` — 反差消失,卡片"看不见"
- ❌ `bg-stage` 上放 `bg-stage` — 同上
- ❌ `bg-page` 上放 `bg-page` 白卡 — 必须靠 border 凑反差,违反"无描边"

**自检**:任何卡片 / 容器 / 子元素的 `background` 必须比父级**深一阶或浅一阶**,不允许同色叠同色。

### 配色铁律

- **品牌橙 `--brand` 是唯一强调色**——不要再引第二种红/橙/黄
- **蓝色 `--accent-blue` 仅"未来 / 对照 / 辅助"语义**,不能跟橙色平等使用
- **红绿黄只用真正的语义场景**(成功/失败、上涨/下跌、利好/利空、警告/危险)——**不要当装饰色**
- **深色 `--dark-bg` 仅用关键过渡页**(封面、战略方向),单文档不超过 2 张,**不能连续两张**

### 灰阶端点例外(严格白名单)

仅两类允许直接出现,token 化反降可读性:

- `#fff` `#000`(纯色端点)
- `rgba(0,0,0,0.025)` `rgba(255,255,255,0.x)`(透明遮罩)

**禁止**:`#333` `#555` `#666` `#777` 等纯灰。这些不是暖色调,与 `--ink-1: #2a2320` / `--ink-2: #6d635a` / `--ink-3: #9a8c7e` 的暖色调不一致,直接用会破坏暖底体系的色相统一。**必须改用 ink token**。

**任何带色相**(橙/蓝/绿/暖米)必须 token 化,无例外。

---

## 2. 反 AI slop 清单

绝对禁止的视觉手法(出现即失败):

- ❌ 渐变背景滥用(尤其多色彩虹/紫粉渐变)
- ❌ emoji 装饰(💡⚠⛔📊★ 等)——用 lucide-style 内联 SVG 替代
- ❌ "圆角卡片 + 左边竖条强调色"(`border-left: 4px solid`)
- ❌ 大块色块对比(整块绿底 vs 整块红底承载利弊)
- ❌ 装饰性 `border: 1px solid` (只为"看起来像有边界")
- ❌ 滥用字体(Inter / Roboto / Arial / Fraunces / 系统默认无中文回退)
- ❌ 未审视的等宽数字/零形态(时间、页码、编号、价格直接套 mono,导致 `0/O` 难辨)
- ❌ 用 SVG 画图像(画人物/物品/场景)——用占位符代替
- ❌ "数据泔水"(没有实际意义的数字、图标、stats 填空)
- ❌ 整页深色 + 浅色文字反转 + 渐变色块(不是真正的 dark slide)

### 必备的克制视觉

- ✅ `box-shadow` 三档(subtle / medium / strong)承载浮起感
- ✅ `text-wrap: pretty` / CSS grid / `oklch()`
- ✅ 留白 + 字重 + 字号 scale 承载层级
- ✅ 内联 SVG(stroke-width 2 / linecap round / linejoin round 的 lucide 风格)

---

## 3. 同类组件外形对齐

### F 类标签家族(F01-F04)

**容器维度统一**(差异只在颜色和内部图形上承载语义),**内容字号/字体允许微调以补偿基线**:

| 维度 | 统一值 |
|---|---|
| 高度 | `22px` |
| padding | `0 10px` |
| 圆角 | `var(--radius-sm)` |
| line-height | `1` |
| display | `inline-flex` 居中 |

允许差异化:
- F01 tag: 灰底 + 字重 600 + 字号 12px
- F02 status-badge: 白底 + 实色描边(语义) + 6px 圆点 + 字号 12px
- F03 priority-tag: mono 字体 + 实色背景 + 字重 700 + **字号 11px**(mono 度量天然偏大,降一档补偿基线;或保留 12px 加 `transform: translateY(0.5px)`)
- F04 new-tag: 橙底白字 + 字重 700 + **不加 min-width**,靠 padding 自然撑开,避免 P0/P1/P2 形状偏方而 P3 偏长

### 卡片家族(C01-C03 / B04 / D01 / D06 / D08 / K05.plan-cell 等)

外形必须**完全统一**:

| 维度 | 统一值 |
|---|---|
| 背景 | `var(--bg-page)` 白底 |
| 圆角 | `var(--radius-xl)` |
| 阴影 | `var(--shadow-subtle)` |
| hover | `box-shadow: var(--shadow-medium)` |
| 描边 | **无** |

差异化:padding / 内部布局 / 列数。

### N 类提示块(分两组外形)

**N 类不属于卡片家族,但内部分两组外形,根据是否承载交互判断:**

| 子类 | 代表 | 外形 | 适用 |
|---|---|---|---|
| **纯提示型** | N01 callout-tip / N02 callout-summary / N03 callout-warning / N04 callout-danger | `bg-warm` 暖底 + 实色描边(语义) + 12px 圆角,**无阴影、无 hover** | 静态信息展示、状态/语义标注 |
| **行动型** | N05 callout-tldr / N06 decision-ask | `bg-page` 白底 + `radius-xl` + `shadow-subtle` + hover 加深(沿用卡片家族外形) | 内嵌按钮/选项链路、需要点击的"行动召唤"块 |

**判断流程**:新增 N 类组件先选纯提示型;**仅当组件需要承载交互按钮或选项链路**(用户必须做出动作)时才走行动型。两组外形不可混搭。配色仍走 §1 配色铁律(品牌橙=主结论 / 蓝=未来对照 / 灰阶=次级 / 红绿黄=真语义)。

### 设备容器家族(H03/H04 phone-mockup / L01-L03)

5 个设备容器**外塑统一**,仅外形圆角/尺寸允许差异化(语义:真实设备轮廓):

| 维度 | 统一值 |
|---|---|
| `box-shadow` 常态 | `var(--shadow-strong)`(设备比卡片"重") |
| hover transform | `translateY(-3px)` |
| hover 阴影 | 加深一档 |
| `transition` | `var(--dur-slow) var(--ease-standard)` 比卡片慢,更"实物感" |
| 外壳颜色 | `var(--phone-frame)` 统一深灰,**禁止纯黑** |
| 内屏圆角 | 比外壳圆角小 12-14px(视觉嵌入感) |

> **L04 iframe-embed 不属于设备容器**——它是嵌入子文件用的通用容器(浏览器 chrome 风格),没有真实设备轮廓,沿用卡片家族外形(`bg-page` + `radius-xl` + `shadow-subtle`),**不要**按设备铁律加 `shadow-strong` / 金属外壳。

---

## 4. 微动效统一

所有"白底浮起卡片"必须有 hover 反馈:

```css
.xxx-card { box-shadow: var(--shadow-subtle); transition: box-shadow 0.2s ease; }
.xxx-card:hover { box-shadow: var(--shadow-medium); }
```

**特殊场景**(H/L 设备容器更明显的"抬起"):

```css
.phone-mockup { transition: box-shadow 0.25s ease, transform 0.25s ease; }
.phone-mockup:hover { transform: translateY(-3px); box-shadow: 加深; }
```

**不加 hover 的边界**:
- 表格类(coverage-matrix)——hover 没意义
- 对话演示类(M 系列)——演示场景不需要交互反馈
- 文本列表行(summary-item / story-bullets)
- 文档容器(component-block 自身)

---

## 5. 圆角语义

### Token 体系

```css
--radius-xs: 4px;      /* 极小元素:F 类标签内嵌徽章、小标签 */
--radius-sm: 8px;      /* 标签、小按钮、toc 分组 */
--radius-md: 12px;     /* 输入框、内嵌卡片、聊天气泡 */
--radius-lg: 14px;     /* 主按钮 */
--radius-xl: 16px;     /* 卡片 */
--radius-2xl: 24px;    /* 大组件、强调容器 */
--radius-pill: 999px;  /* Pill 形态 chip */
/* 注: 手机壳外框圆角(48px)由 --phone-radius 单独管理,仅 APP 骨架消费 */
```

### 例外规则(不 token 化的合理场景)

1. **设备外形圆角**(36/40/44/28/18 等)是真实设备尺寸,token 化反失真
2. **聊天气泡的不对称圆角**(如 `14px 14px 4px 14px`)是单边直角语义
3. **滚动条 / home indicator 等装饰元素**(2-3px)极小尺寸合理

---

## 6. 编号体系(永不变原则)

A-P 共 14 大类、88 个组件。**编号一旦定下永不变**:

- 删除组件:**不删,标 deprecated**(或重组到新分类,如曾把 K07-K11 整体迁到新建 M 类)
- 新增组件:加在对应分类**末尾**(如 A06 之后是 A07)
- 编号位置不复用、不重排
- 用户用编号下指令(如"用 B04 渲染这块"),编号变化会导致所有历史 prompt 失效

### 命名差异化

字母选择避免歧义:**不用 G 和 J**(G/J 在某些字体里看着像)。改用 N(Note)、X 等替代。

### 组件 × 骨架适配矩阵

不是所有组件都适合塞进所有骨架。"画廊文档应有所有组件"的认知是对的(组件代码本.html 是单一权威),但**3 个骨架是带场景的 demo,不是画廊**——硬塞不适配的组件反而误导 AI 在错误场景使用。

| 组件类别 | 横向 PPT | 纵向汇报 | APP 原型 | 备注 |
|---|---|---|---|---|
| A 基础排版 / B 数据展示 / F 标签状态 | ✅ | ✅ | 部分 | 横纵通用,APP 仅 F 类标签和小数据 |
| C 卡片对比(C01-C03) / D 流程时间(D01-D08) | ✅ | ✅ | ✗ | 宽容器,APP 390px 放不下 |
| C10 diagnosis-card | ✅ | ✅ | ✗ | 4 列宽容器 |
| D10 roadmap-swimlane | ✅ | ✅ | ✗ | 时间轴 4-5 列 |
| E 表格(E01-E04) | ✅ | ✅ | ✗ | 表格宽度需求 |
| H 媒体嵌入 / I 布局结构 | ✅ | ✅ | ✗ | 文档结构件 |
| K PPT 专属(K01-K05) | ✅ | ✗ | ✗ | 横向独家 |
| L 设备容器(L01-L03) | ✅ | ✅ | 部分 | L01-L03 设备外壳;APP 自身就是手机壳,不嵌套 |
| M 对话演示(M01-M08) | ✅ | ✗ | ✅ | 聊天界面专属;纵向汇报无场景 |
| N 提示块 N01-N04 纯提示型 | ✅ | ✅ | ✅ | 通用 |
| N05 callout-tldr / N06 decision-ask 行动型 | ✅ | ✅ | ✗ | 决策卡需宽幅 |
| P 占位状态(P01-P03) | ✅ | ✗ | ✅ | 静态汇报无"加载中" |
| X 按钮代码 | ✅ | ✅ | ✅ | 通用 |

**判断原则**:
- 骨架内 demo slide 的存在意义是"教 AI 在什么场景用这个组件",所以**不适配的组件就不该 demo**——硬补会让 AI 误以为"这组件什么场景都能用"
- 增删组件时先对照本表更新,再决定补 demo 的骨架范围

---

## 7. Token 与组件级改动的同步纪律

### Token 改动(颜色 / 字号 / 间距 / 圆角 / 阴影 / 字体)

`assets/tokens.css` 是物理唯一真相源。加新 token 时必须：

1. 先改 `assets/tokens.css`
2. 再更新 `design-tokens.md` 的人类说明
3. 最后运行 `bash assets/validate-tokens.sh`

不要再把 token 复制进各 HTML 的 `:root`。assets/ 内 4 个 HTML 只通过 `<link rel="stylesheet" href="tokens.css">` 消费 token(同目录,相对路径不需要前缀)。

### 组件级 CSS 改动

任何**组件 CSS 改动**(不只是 token)必须 grep 验证在 4 个真相源全部同步:
1. `assets/组件代码本.html`
2. `assets/骨架-横向PPT.html`
3. `assets/骨架-纵向汇报.html`
4. `assets/骨架-APP原型展示.html`(如适用)

**典型踩坑**:改造只在组件代码本 + 横向骨架做,纵向骨架版本带着 `border-left: 4px` `border: 1px solid var(--border)` `整块色块填充` 等老态独自存活——4 个真相源不同步会让设计语言出现长期分裂。

**改完跑 `bash assets/validate-tokens.sh`，必要时再用这两条 grep 辅助确认清零**:
```bash
grep -E "border-left:|border: 1px solid var\(--border" 4个文件
grep -E "background: var\(--brand-soft\); padding|layer-1.*background:" 4个文件
```

### 已废弃别名(全部从 tokens.css 删除)

历史曾存在的 deprecated 别名已**全部从消费方迁移到正名并从 tokens.css 删除**。**当前 tokens.css 不存在任何别名层**——所有引用必须使用正名 token。

如果新代码里看到下列旧名,说明历史遗漏,按表替换:

| 旧名 | 正名 |
|---|---|
| `--ink-soft` | `--ink-2` |
| `--green-from` | `--path-start` |
| `--orange-to` | `--path-end` |
| `--lh-tight` / `--lh-normal` / `--lh-relaxed` | `--lh-doc-*` 或 `--lh-deck-*`(看场景) |
| `--semantic-info` / `--semantic-info-soft` / `--semantic-info-text` | `--accent-blue`(0.08 透明度时直接用 `rgba(46,134,171,0.08)`) |
| `--semantic-error*` | `--semantic-danger*` |
| `--z-modal` / `--z-toast` | 不再有更高层级,如需扩展先扩 token |
| `--dur-instant` / `--dur-fast` / `--dur-slower` | `--dur-base`(220ms) 或 `--dur-slow`(360ms) |
| `--ease-in` / `--ease-out` / `--ease-spring` | `--ease-standard` |
| `--space-10` | `--space-9`(96px) 或自行写 px |
| `--radius-phone` | `--phone-radius`(仅 APP 骨架) |

---

## 8. 多版本文件处理

汇报材料常见同名 + V1/V2/V3...V14 版本。规则:

- **只读 V 数最大那个**(V14 是最终版,前面是历史迭代过程)
- **除非用户明确要求"对比版本演进"**才读旧版
- 不要混读,会引入过时数据

---

## 9. M 类对话演示边界

### 设计原则

**位置 + 颜色 + 圆角朝向**承载身份(iMessage 风格):

| 角色 | 对齐 | 颜色 | 单边直角位置 |
|---|---|---|---|
| 用户 | 右对齐 | 橙底白字 | 右下 4px |
| AI | 左对齐 | 灰底深字 | 左下 4px |

**不加头像、不加 speaker 标签**——上述三维度已足够区分。

### 间距节奏

- 消息组之间(不同人切换):`gap: 10px`
- 同一 AI 消息内(气泡 + 卡片):`gap: 8px`
- 选项卡内多选项:相邻选项用 1px 分隔线，价格固定在右侧
- 不同场景切换(M04 chat-divider):`margin: 10px 0`

### 子组件清单(全套用)

M01 chat-stage 容器 / M02 chat-bubble 气泡 / M03 chat-choice 车型选择式选项 / M04 chat-divider 场景分隔 / M05 chat-card-inline 内嵌业务卡 / M06 context-chips AI 信号 / M07 reset-btn 重置按钮 / M08 typing-indicator AI 正在输入

---

## 10. 章节分隔页(横向 PPT 专用)

不要做"光秃秃只有大数字 + 章节名"的章节页——信息量太少,翻过去用户没收获。

**必须包含**:

```
[大数字 02]
[章节名 h2]
[chapter-lead] 章节核心结论(一句话,18-24px)
[chapter-toc] 子主题清单(3-5 行,每行带 → 箭头)
```

详见 K03 chapter-divider 组件。

---

## 11. 封面默认浅色

封面默认 `.cover` 浅色(白底 + ink 主墨色),**需要深色才加 `.cover.dark` 修饰**——避免每篇 PPT 都用渐变深色封面这种 AI slop 套路。

每文档**最多 2 张深色**,且不能连续两张。

---

## 12. 状态徽章(F02)的描边是语义

F02 用实色描边 + 实色圆点表达状态(planning / doing / done / blocked / paused)。**这个描边不是装饰,是语义**——5 种状态用 5 种颜色编码。

类似的:
- ghost-button 描边是按钮的本质(透明背景 + 描边)
- inline-code 描边是代码标识
- E03 coverage-matrix 内部 hairline 是表格行列分隔语义

**这些保留,不要因为"无描边原则"误删**。

---

## 13. PPT 文本写作规则(中文场景)

PPT 不是 markdown 截图——文本写作必须遵守:

### 13.1 标题不换行
- 主标题(h2 / 卡片 h3 / summary-item .s-label)**每行 ≤14 个汉字**
- 超过 14 字必须精简,不允许换行
- 反例:"AI 产品经理:需求引导层和容器供给层之间的翻译者"(23 字)→ 精简成"AI 产品经理:引导和供给之间的翻译者"(17 字 还多)→ 再精简"AI PM 是引导和供给的翻译者"(13 字)

### 13.2 长文本句号换行
- 一段超过 35 字的描述,**在句号 / 分号处用 `<br>` 换行**
- 让换行点落在语义完整的位置,不让浏览器在词中间折断
- 反例:`<p>原策略产品方向的 headcount 已批。我们的建议不是新增资源,而是将岗位定义...这不是新增投入,是资源方向的重新校准。</p>` 一坨
- 正例:`<p>原 headcount 已批,建议是<strong>转定义不新增</strong>。<br>同样一个人,投在 AI 验证上的产出价值更高。</p>`

### 13.3 全角标点(纯中文场景)
- 所有标点用全角:**, → ,** **. → 。** **: → :** **; → ;** **( ) → ( )**
- 数字与单位之间空格保留(如 `17 倍` `2-3 倍`)
- 半角破折号 `--` 改全角 `——`
- 检查命令:`grep -n "[a-zA-Z0-9],\|[a-zA-Z0-9]\.\|[一-龥],\|[一-龥]\.\|[一-龥]:" 文件名` 找出残留

#### ⚠️ 批量替换的关键陷阱
**绝对禁止**用 `re.sub(r">([^<]*)<", ...)` 这种"匹配 HTML 文本节点"的简单正则做全文替换——会**误伤 `<script>` 块内的 JS 代码**,把 `addEventListener('click', prev);` 替换成 `addEventListener('click'，prev);`,导致键盘翻页等所有交互失效。

**正确做法**(Python 示例):
```python
# Step 1:先排除 <script> 和 <style> 区
body_start = content.find("<body")
body_end = content.find("</body>")
# Step 2:在 body 区内,先用 placeholder 替换 script/style 块,处理后再还原
import re
script_blocks = []
def stash(m):
    script_blocks.append(m.group(0))
    return f"___SCRIPT_PLACEHOLDER_{len(script_blocks)-1}___"
body_text = re.sub(r"<script>.*?</script>", stash, body, flags=re.DOTALL)
body_text = re.sub(r"<style>.*?</style>", stash, body_text, flags=re.DOTALL)

# Step 3:对纯文本做半角→全角
body_text = re.sub(r">([^<]*)<", text_replace, body_text)

# Step 4:还原 script/style 块
for i, b in enumerate(script_blocks):
    body_text = body_text.replace(f"___SCRIPT_PLACEHOLDER_{i}___", b)
```

**自检**:替换完成后必须 grep `<script>` 块内不能出现 `，` `。` `；` `:`(全角)。

### 13.4 信息密度上限(每页)
- 文字段落:**≤ 2 个 `<p>`**,每段 ≤ 3 行
- bullets:**≤ 5 项**,每项 ≤ 1 行
- 卡片家族(C/D 类):**每张卡 ≤ 2 段**,每段 ≤ 2 行
- 超过密度上限**必须拆页**,不允许"挤一挤就放下"

### 13.5 段落内左对齐基线
- 同一卡片/容器内,所有文本块的左对齐基线必须一致
- h3 是 flex 带数字 chip 的,ul/p 必须 padding-left 对齐到 h3 文字部分(不是 chip)
- 反例:`.layer h3` 数字 chip 32px + gap 12px = 文字左边距 44px,而 `.layer ul` padding 0,文字基线差 44px → 视觉错位
- 修复:`.layer ul { padding-left: 44px; }` 让 ul 文字与 h3 文字同基线

### 13.6 PPT 文案末尾不带句号
- PPT 里的短文本(标题、bullets 单项、卡片简短描述)**末尾不带句号**——句号让文本显得"完结而凌乱"
- **完整长叙述句**仍可带句号(如 highlight 内多句话、quote 引用文)
- 判断标准:**单行简短表达 → 去句号** / **多句叙述 → 保留**
- 反例:`<li>方案召回是 AI PM 工作的基础设施。</li>`(去掉句号)
- 正例:`<p>原 headcount 已批,建议是<strong>转定义不新增</strong>。<br>同样一个人,投在 AI 验证上的产出价值更高</p>`(中间句号保留,最后一句去)

### 13.7 PPT slide 默认底色:暖底白卡浮起
- **所有 `.slide` 默认底色 = `var(--bg-warm)` 暖米**(不是 bg-page 白)
- **白卡组件**(C01-C03 / E01 等)在 slide 暖底上靠**阴影 + 背景反差**自然浮起
- **反例**:slide 默认 bg-page 白,卡片也是 bg-page 白 → 卡片"消失",必须靠 border 凑反差,违反"无描边"原则
- **特殊**:封面 `.slide.cover` 也用 bg-warm(不再保留 bg-page 白),让全 deck 节奏统一;深色页 `.slide.dark` 不变

### 13.8 表格在暖底页上必须是白卡
- E01 team-table / E02 data-table 等表格组件**整体必须是白卡形态**(`background: bg-page` + `box-shadow: subtle` + `border-radius: xl`)
- **反例**:旧版 E01 用 `th { background: var(--bg-warm); }` 表头暖底——在 slide 暖底上**和背景融合,表头消失**
- **修复**:表格本身白底浮起,th 用 `rgba(0,0,0,0.025)` 极淡灰底区分,而非 bg-warm

---

## 13bis. 汇报材料文本规则(纵向场景)

§13 是针对 PPT 的。纵向汇报是连续滚动阅读,规则不同:

### 13bis.1 标题上限
- 主标题 / h2 / 卡片 h3 ≤ **24 个汉字**(连续阅读下能一行读完)
- 比 PPT 高出 10 字,适应充分叙述

### 13bis.2 段落密度
- 允许 5-8 行的长段落(连续阅读节奏)
- bullets 上限 8 项(信息密度可以高)
- 不必如 PPT 那样严格拆页

### 13bis.3 标点
- 句号正常使用(与连续阅读节奏一致)
- 其余全角规则与 §13.3 一致

### 13bis.4 默认底色
- 骨架外层 = `--bg-page` 白(与 PPT 不同)
- section 容器 = `--bg-warm` 暖米
- 卡片 = `--bg-page` 白(浮在 section 上)

---

## 14. K01 vs K02 切换原则

PPT 页码与章节进度二选一,按页数:

| 页数 | 用 | 原因 |
|---|---|---|
| **≤ 10 页** | K02 progress-dots 章节进度 | 短 deck,圆点能数清楚 |
| **11-20 页** | K01 page-number 精确页码 | 中长 deck,圆点太挤反而看不清进度 |
| **>20 页** | K01 page-number + 章节分隔页强化 | 进度依靠章节,不靠数字 |

实施:在 `<body>` 加 `class="show-page-number"` 切换到 K01 页码模式。骨架默认 K02,需要用 K01 时主动加 class。

---

## 15. 检查表(写代码前自问)

- [ ] 是否完整读了文档?(Phase 1)
- [ ] 是否给用户呈现了页面规划?(Phase 2)
- [ ] 是否给用户呈现了组件映射?(Phase 3)
- [ ] 卡片白底 + 浮在 component-preview 暖底上?
- [ ] 没有 emoji,只有 lucide SVG?
- [ ] 所有裸 hex 都集中在 `assets/tokens.css`，组件用 `var()`?
- [ ] F 类标签外形完全统一?
- [ ] 卡片家族外形完全统一?
- [ ] hover 微动效都加了?
- [ ] chrome-cdp 截图验证了?
- [ ] **PPT 文本规范全部对照 §13**(横向骨架场景):标题 ≤14 个汉字 / 长文本句号 `<br>` 换行 / 全角标点 / 信息密度 ≤2 段 ≤5 bullets / 段内基线左对齐 / 末尾不带句号
- [ ] **汇报材料文本规范全部对照 §13bis**(纵向骨架场景):标题 ≤24 个汉字 / 段落允许 5-8 行 / 句号正常使用 / bullets ≤8 项
- [ ] **页数切换对照 §14**:>10 用 K01 页码,≤10 用 K02 进度点

---

## 16. 无障碍底线

汇报材料发给视障同事 / 法务合规审查会被打回。以下为底线:

### 16.1 颜色对比度(WCAG AA 4.5:1)
- `--ink-1` on `--bg-page` → 13.6:1 ✅
- `--ink-2` on `--bg-page` → 5.7:1 ✅
- `--ink-3` on `--bg-page` → 3.4:1 ⚠️ 仅用于出处、caption,**不能用作主要文字**
- `--brand` on `--bg-page` → 3.5:1 ⚠️ **不能作为文字色**,仅用作背景 / 边框 / 装饰
- `--brand-text` on `--brand-soft` → 6.4:1 ✅ 作为橙色主题内的文字

### 16.2 键盘可达性
- 翻页快捷键(→ ← Space PageDown)必须有 visible focus ring
- 所有 `<a>` `<button>` 保留默认 outline 或自定义 `:focus-visible` 样式
- 骨架左侧导航、toc 项需能 Tab 递进

### 16.3 语义可读
- 装饰性图标 SVG 加 `aria-hidden="true"`
- 有语义的图标 SVG 加 `<title>` 描述
- F02 status-badge 颜色不能作为唯一语义载体(色盲不可见)——必须伴随文字标签

### 16.4 动画与闪烁
- 避免 > 3Hz 闪烁(光敏性癫痫阈值)
- 尊重 `prefers-reduced-motion: reduce`:
  ```css
  @media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
  }
  ```

### 16.5 文档 title
- 每个骨架使用时必须改 `<title>`(默认"组件代码本"不能用),以便多 tab 中识别

---

## 17. 灰阶白名单(三色 ink + 三层背景)

早期反复出现"该用 ink-2 还是 ink-3""背景该用 bg-page 还是 bg-warm"的纠结。规则收紧到白名单:

### 文字色

| Token | 用途(白名单) | 禁用场景 |
|---|---|---|
| `--ink-1` | h1 / h2 / h3 / lead 引导段 / 卡片正文 / table tbody | 不能用作引用 cite / 出处 |
| `--ink-2` | p 段落正文 / 列表项 / 卡片描述 / 引用 cite 主体 / table thead | 不能用作 caption / 出处(对比度不够强) |
| `--ink-3` | source-cite 出处 / caption / placeholder 描述 / 时间戳 / 数据卡 .stat-source | **绝对不能作为主要文字色** |

**三色齐用一行**:正文(ink-2)+ 关键词强调(ink-1 或 brand)+ 出处(ink-3),叠出层次。

### 背景色

| Token | 用途(白名单) |
|---|---|
| `--bg-page` | 卡片(C01/B04/D01...)/ 弹窗 / 白名单 phone 内屏 |
| `--bg-warm` | body 整页底色 / 章节分隔区 / N 提示块 / phone-shell 外底 / 占位状态图标 |
| `--bg-stage` | APP 原型最外舞台 / 多设备展示外底 |

> **三层背景的目的是创造"白卡浮起"层次**(白卡贴在暖底上)。如果 V03 用错了,白卡和背景对比就垮了。

---

## 18. F03 mono 字体的基线补偿

F03 priority-tag(P0/P1/P2)用 mono 字体,有两个常见踩坑:

**1. mono 度量偏大**
JetBrains Mono / Menlo 在相同 font-size 下,视觉上比 Inter 高 1-1.5px。F01-F04 容器统一 22px 高,F03 直接套 12px 会"塞满"——**必须降到 11px**,或者 12px 配 `transform: translateY(0.5px)`。

**2. line-height 不能用 normal**
Mono 字体在 `line-height: normal` 下行高被算成 ~1.4,容器 22px 装不下,会撑高 1px。**必须显式 `line-height: 1`** 配 `display: inline-flex; align-items: center` 才能稳定垂直居中。

**3. 不要用 mono 写正文**
Mono 字间距固定,中文字间距视觉拉宽,密度奇怪。仅限 F03 / 代码块 / 数字标识符(版本号、ID)。

---

## 19. 数字 0 与等宽字体识别规则

时间、页码、编号、价格、KPI 这类信息不是装饰,它们的第一目标是快速辨认。默认 mono 字体如果没有处理 `0/O`,会让页面带上"AI 默认值"痕迹。

执行规则:

- ID / 页码 / 日期 / 价格 / KPI / 计时:必须使用 `tabular-nums slashed-zero`,并补 `font-feature-settings: "tnum" 1, "zero" 1` 作为兜底。
- `A01` `B10` 这类组件编号可以继续用 mono,但必须开启 slashed-zero,降低 `0/O` 混淆。
- 正文、普通标签、说明文字不使用 mono,避免工程感和中文间距异常。
- 如果做纯时间显示(如 `00:01`),优先选择支持斜杠零的字体或显式开启 zero feature;不要只靠系统默认 mono。

---

## 20. 背景层叠规则(暖底白卡浮起)

整篇视觉系统建立在"暖底页 + 白卡浮起"上。这意味着:

### 1. 不要在白卡内嵌套白卡

```html
<!-- ✗ 错 -->
<div class="card">
  <div class="card">嵌套</div>
</div>

<!-- ✓ 对 -->
<div class="card">
  <div class="card-section" style="background: var(--bg-warm); padding: ...;">
    需要分隔的次级区域
  </div>
</div>
```

白卡内只能用 `bg-warm`(暖底)做次级背景——保持"白卡只有一层"。

### 2. 背景对比度顺序固定

`--bg-stage` < `--bg-warm` < `--bg-page`(从深到浅,与 §1 层级一致)。
卡片永远是最浅的(`bg-page`),底层永远是较深的(`bg-warm` / `bg-stage`)。**禁止反转**——会让白卡看起来"陷下去"而不是"浮起来"。

### 3. body 底色不能改

每个骨架 `body { background: var(--bg-warm); }`(纵向 / 组件代码本)或更复杂渐变(横向 PPT)。**禁止改成纯白或更浅**——会让白卡失去浮起感。

### 4. 深色 slide 的边界

横向 PPT 允许 `.slide.dark`(章节分隔页 / 引用 hero),纵向汇报禁止深色大色块(>50% 面积)。理由:

- 横向: slide 是离散页,深一页可以做节奏对比
- 纵向: 滚动连续,大色块会形成"墙",阅读节奏被打断

---

## 21. 编辑模式约定(给使用者)

骨架预留了 `__edit_mode_*` 协议入口,让使用者可以在浏览器里直接调试 token 而不重新加载。**注意:这是给本地调试用的,导出 PDF 时编辑控件会被 print 样式自动隐藏**。

### 启用流程
1. 在浏览器打开骨架 HTML
2. 看到右下角(或顶部)的"编辑"按钮——这是骨架已经预先注入的
3. 点击进入编辑模式,可以:
   - 实时改 brand 色 / 字号 / 间距(通过 CSS 变量)
   - 改完再点击"保存"会发 `__edit_mode_set_keys` 把改动写回文件

### 不要在编辑模式下做的事
- **不要直接改 markup 结构**——编辑模式仅适合 token 微调,不适合大改版
- **不要在没确定方向时无脑改 token**——每改一处 token,可能影响 88 个组件的多处。建议改前先在 design-tokens.md 留迹
- **导出前关闭编辑模式**——避免编辑控件残留进 PDF

### 详细协议
见根目录 prompt 里的"Tweaks"段落——`__edit_mode_available` / `__edit_mode_set_keys` / `__edit_mode_dismissed` 三个事件的发送顺序。骨架已经写好,不需要修改。
