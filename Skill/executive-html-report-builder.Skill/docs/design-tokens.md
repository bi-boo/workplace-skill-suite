# Design Tokens · HTML 模板系统

`tokens.css` 是物理唯一真相源，本文件是给人看的 token 说明与决策表。改 token 时先改 `tokens.css`，再同步更新本文件；4 个 HTML 通过 `<link rel="stylesheet" href="tokens.css">` 消费 token。

---

## Token 决策表（什么时候用哪个）

AI 常错配 token（如 ink-3 当主标题色）。写代码前对下表。

### 文本颜色
| 场景 | token | 举例 |
|---|---|---|
| 主标题 h1/h2/h3 | `--ink-1` | slide 标题、卡片标题 |
| 正文、lead | `--ink-2` | 段落、引导段 |
| 辅助、出处、单位 | `--ink-3` | source-cite、caption、辅文 |
| 深底上的主文本 | `#fff` 直接用 | dark slide 标题 |
| 深底上辅助文本 | `rgba(255,255,255,0.75)` | dark slide 下的 lead |

### 背景颜色（必须层叠，参 design-principles §1）
| 位置 | token |
|---|---|
| body / page 默认 | `--bg-page` |
| section 容器 / preview / slide 默认 | `--bg-warm` |
| 卡片（浮在暖底上） | `--bg-page` |
| APP 骨架最外舔台 | `--bg-stage` |
| 过渡页、金句页 | `--dark-bg` |

### 哪些状况用哪个强调色
| 场景 | token | 说明 |
|---|---|---|
| 唯一品牌强调、主线判断 | `--brand` | 不要另起二色 |
| 未来 / 对照 / 辅助 | `--accent-blue` | 不能跟橙色平等 |
| 起点→终点 path | `--path-start` → `--path-end` | D08 transition、转化类 |
| 成功 / 上涨 / 利好 | `--semantic-success` | 真语义场景 |
| 危险 / 下跌 / 利空 | `--semantic-danger` | 真语义场景 |
| 警告 / 注意 | `--semantic-warning` | 真语义场景 |

### 陰影选择
| 场景 | token |
|---|---|
| 默认白卡 | `--shadow-subtle` |
| hover 抬起 / 浮层 | `--shadow-medium` |
| 设备容器（H/L 类）常态 | `--shadow-strong` |

### 圆角选择
| 场景 | token |
|---|---|
| 卡片、主要容器 | `--radius-xl` (16px) |
| 大容器、强调区 | `--radius-2xl` (24px) |
| 按钮 | `--radius-lg` (14px) |
| 输入框、内嵌卡、聊天气泡 | `--radius-md` (12px) |
| 标签、小按钮、toc 分组 | `--radius-sm` (8px) |
| F 类标签 | `--radius-xs` (4px) |
| chip / pill | `--radius-pill` |

---

## 颜色

物理定义在 `assets/tokens.css` 的 `:root` 中。以下片段用于查阅，**必须与 tokens.css 完全一致**，不要复制到 HTML：

```css
:root {
  /* 墨色（文字层级） */
  --ink-1: #2a2320;          /* 主标题，最深 */
  --ink-2: #6d635a;          /* 正文 */
  --ink-3: #9a8c7e;          /* 辅助/说明 */

  /* 品牌色（橙色家族） */
  --brand: #FF6B35;          /* 唯一品牌橙，所有强调元素 */
  --brand-soft: #FFEBDD;     /* 浅底（标签底、引用底） */
  --brand-text: #C14A1D;     /* 浅底上的文字 */
  --brand-hover: #e85a25;    /* 白底强调文字 / 主按钮 hover */

  /* 辅助色 */
  --accent-blue: #2e86ab;    /* 蓝色辅助（card-blue / vs-future） */
  --path-start: #2E7D6A;     /* 路径/转化起点色（D08 transition 起点 / from 点） */
  --path-end: var(--brand);  /* 路径/转化终点色 = 品牌橙 */

  /* 背景 */
  --bg-page: #fff;           /* 主页面底色 */
  --bg-warm: #FAF7F3;        /* 暖米底，次级背景（卡内子元素） */
  --bg-stage: #E8E4DE;       /* 外层暖米（手机壳预览场景） */
  --dark-bg: #1a1a2e;        /* 深色过渡页（每文档不超过 2 张） */

  /* 边框 */
  --border-soft: #e8e8e8;    /* 卡片淡边 */
  --border-divider: #f0f0f0; /* 列表内分隔线 */
  --border-hairline: rgba(0,0,0,0.06);  /* 极细分隔 */

  /* 装饰深色（手机壳、深色渐变末端） */
  --phone-frame: #1d1a18;    /* 手机壳深墨色（不用纯黑） */
  --gradient-dark-end: #2d1810;  /* 深色渐变末端（cover/dark slide） */

  /* 组件专用色（仍由 token 管理，避免 HTML 内散落裸 hex） */
  --chat-ai-bg: #e9e9eb;
  --status-neutral: #d1d5db;
  --code-bg: #1a1a1a;
  --code-text: #d4d4d4;
  --code-token-tag: #569cd6;
  --code-token-attr: #9cdcfe;
  --code-token-string: #ce9178;
  --code-token-comment: #6a9955;
  --browser-chrome: #2a2620;
  --browser-dot-red: #ff5f56;
  --browser-dot-yellow: #ffbd2e;
  --browser-dot-green: #27c93f;
  --metal-top: #c4c1bc;
  --metal-bottom: #8a8682;

  /* 语义色（提示块、状态、利弊对比） */
  --semantic-success: #1a8754;     /* 成功/上涨/利好 绿 */
  --semantic-success-soft: #E6F4EC;
  --semantic-success-text: #146C43;
  --semantic-warning: #D89614;     /* 警告/注意 黄 */
  --semantic-warning-soft: #FFF4D6;
  --semantic-warning-text: #8A5A0B;
  --semantic-danger: #D33D2C;      /* 危险/下跌/利空 红 */
  --semantic-danger-soft: #FCE8E5;
  --semantic-danger-text: #A02E1F;
}
```

> 已删除以下 token，新代码禁止使用：`--ink-soft`(改 `--ink-2`)、`--green-from`(改 `--path-start`)、`--orange-to`(改 `--path-end`)、`--semantic-info*`(改 `--accent-blue` / `--semantic-danger*`)、`--semantic-error*`(改 `--semantic-danger*`)。

### 语义色规则

- **绿/红/黄/蓝**只用于真正有"语义"的场景：成功/失败、上涨/下跌、利好/利空、警告/危险——**不要把它们当装饰色用**。
- 装饰场景（卡片层级、章节区分）只用品牌橙 + 蓝辅助 + 灰阶，不要引入红绿黄。

### 灰阶白名单（严格）

仅 `#fff` `#000` 与透明遮罩（`rgba(0,0,0,0.025)` `rgba(255,255,255,0.x)`）允许直接出现。

**禁止**：`#333` `#555` `#666` 等纯灰——这些不是暖色调，与 `--ink-1: #2a2320` `--ink-2: #6d635a` `--ink-3: #9a8c7e` 的暖色调不一致，直接用会破坏暖底体系的色相统一。必须改用 ink-1/2/3 token。

### 用色规则

- **品牌橙 `--brand` 是唯一强调色**。不要再引入第二种红/橙/黄。
- **蓝色 `--accent-blue` 仅作为"未来/对照/辅助"语义出现**，不能跟橙色平等使用。
- **深色 `--dark-bg` 仅用于关键过渡页**（封面、战略方向），单文档不超过 2 张，**不能连续两张**。
- **暖米 `--bg-warm` 用于卡内交互子元素的底色**（输入框、内嵌按钮、占位块）；如果整张卡放在 `--bg-warm` 上，则卡内子元素改用纯白。

---

## 字号 scale（场景差异化 + scope class 重定向机制）

字号是三套场景里**唯一会差异化**的 token——汇报阅读距离 ≈ 50cm,PPT 大屏阅读距离 ≈ 3m,手机壳模拟按真机 1:1。

### 消费规则(必读)

**HTML 里只用通用别名 `--fs-h1` / `--fs-h2` / `--fs-body` 等,不直接消费 `--fs-doc-*` / `--fs-deck-*` 前缀名。** 真正的场景切换靠 `<body class="scope-deck|scope-doc">` 触发 tokens.css 里的 CSS 变量重定向:

| 骨架 | body class | 通用别名最终值 |
|---|---|---|
| 横向 PPT | `scope-deck` | `--fs-h1` → `--fs-deck-h1` (clamp 自适应) |
| 纵向汇报 / 组件代码本 | `scope-doc` | `--fs-h1` → `--fs-doc-h1` (固定 56px) |
| APP 手机壳内 | (无 scope class 影响) | 直接消费 `--fs-phone-*` 前缀 |

例:横向 PPT 骨架第一行 `<body class="scope-deck">` 一旦设定,内部所有 `var(--fs-h1)` 自动解析为 `clamp(48px, 6vw, 96px)`。骨架间组件 markup 可以无差别复制粘贴,字号自动随场景变化。

`tokens.css` 里 `--fs-doc-*` / `--fs-deck-*` / `--fs-phone-*` 是真值定义层,通用 `--fs-h1` 等是消费方使用的别名。**不要在 HTML 里写 `var(--fs-deck-h1)` 这类显式前缀**——会绑死场景,无法跨骨架复用。

行高同理:`--lh-doc-*` / `--lh-deck-*` 是真值,但**没有通用 `--lh-h1` 别名**,消费方需根据骨架类型直接写对应前缀(横向 PPT 用 `--lh-deck-*`,其他用 `--lh-doc-*`)。

### 三套真值定义(供查阅,不是给 HTML 直接用)

```css
/* 在 tokens.css 中定义,HTML 里通过 scope class 间接消费 */

/* 文档场景(纵向汇报、组件代码本) */
--fs-doc-h1: 56px;            /* 封面大标题 */
--fs-doc-h2: 42px;            /* section 标题 */
--fs-doc-h3: 22px;            /* 卡片/组件标题 */
--fs-doc-lead: 23px;          /* h2 下引导段落 */
--fs-doc-body: 19px;          /* 正文 */
--fs-doc-small: 16px;         /* 约束块、列表二级 */
--fs-doc-caption: 15px;       /* 来源、注脚、part-label */
--fs-doc-stat: 64px;          /* 数据大数字 */
--fs-doc-stat-sm: 46px;       /* 多个并排数字 */
--fs-doc-mega: 96px;          /* 超大单 KPI(metric-card) */
--lh-doc-tight: 1.2;
--lh-doc-normal: 1.4;
--lh-doc-relaxed: 1.8;

/* PPT 大屏场景(横向 PPT,1920×1080 基准 + clamp) */
--fs-deck-h1: clamp(48px, 6vw, 96px);
--fs-deck-h2: clamp(36px, 4vw, 64px);
--fs-deck-h3: clamp(22px, 2.2vw, 32px);
--fs-deck-lead: clamp(22px, 2vw, 32px);
--fs-deck-body: clamp(18px, 1.6vw, 24px);
--fs-deck-small: clamp(14px, 1.2vw, 18px);
--fs-deck-caption: clamp(11px, 0.9vw, 14px);
--fs-deck-stat: clamp(48px, 6vw, 96px);
--fs-deck-mega: clamp(72px, 9vw, 144px);
--lh-deck-tight: 1.1;
--lh-deck-normal: 1.3;
--lh-deck-relaxed: 1.6;

/* 手机壳内部(APP 骨架,真机 1:1) */
--fs-phone-title: 22px;
--fs-phone-h: 18px;
--fs-phone-body: 14px;
--fs-phone-caption: 12px;
--fs-phone-stat: 22px;
```

---

## 间距 scale（共用）

```css
:root {
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-7: 48px;
  --space-8: 64px;
  --space-9: 96px;
}
```

**用法约定**：
- 卡片内 padding：`--space-5` 到 `--space-6`
- 卡片之间 gap：`--space-3` 到 `--space-5`
- 章节之间纵向间距：`--space-7` 到 `--space-9`
- 段落上下：`--space-3`

### 节奏（混排时的间距分级）

多组件在同一 section 内混排时，间距按"语义级别"分四档：

| 档位 | 数值 | token | 场景 |
|---|---|---|---|
| 紧凑 | 12px | `--space-3` | 延续关系：part-label→h2 / h2→lead / h3→p |
| 标准 | 24px | `--space-5` | 组件之间默认：stat-row→card-row |
| 章节切换 | 48px | `--space-7` | 新主题：上一组件→新 h2 |
| section 切 | 96px | `--space-9` | 大主题切换：用 `.gap-section` 强制 |

**实施**：用 I06 `.section-wrap` 容器包裹一组组件，CSS owl selector + 语义选择器自动按上述节奏管理子元素 margin。无需手动设置每个组件的间距。

也可在子元素加 utility class 强制覆盖：
- `.gap-tight` → 12px
- `.gap-normal` → 24px
- `.gap-loose` → 48px
- `.gap-section` → 96px

---

## 圆角 scale（共用）

```css
:root {
  --radius-xs: 4px;          /* 极小元素：F 类标签、内嵌徽章、小标签 */
  --radius-sm: 8px;          /* 标签、小按钮、toc 分组 */
  --radius-md: 12px;         /* 输入框、内嵌卡片、聊天气泡 */
  --radius-lg: 14px;         /* 主按钮 */
  --radius-xl: 16px;         /* 卡片 */
  --radius-2xl: 24px;        /* 大组件、强调容器 */
  --radius-pill: 999px;      /* Pill 形态 chip / context-chips */
}
```

> 手机壳外框圆角(48px)由 `--phone-radius` 单独管理，仅 APP 骨架消费，不进入通用 scale。

**禁止**用 `13px` `18px` `20px` `28px` 等表里没有的圆角值。要用就升级到表里。

### 例外说明

设备外形圆角（手机壳 36/40/44px、平板 28/18px、MacBook 14/4px）是**模拟真实设备的固定值**，不应 token 化（token 化反而失真）。这些直接写 px 不视为违规。

聊天气泡的不对称圆角（如 `14px 14px 4px 14px` 表示右下角直角）属于**单边直角语义**，固定值合理。

---

## 阴影（共用，三档）

```css
:root {
  --shadow-subtle:
    0 1px 2px rgba(0,0,0,0.03),
    0 4px 16px rgba(0,0,0,0.04);

  --shadow-medium:
    0 4px 12px rgba(0,0,0,0.06),
    0 12px 32px rgba(0,0,0,0.08);

  --shadow-strong:
    0 40px 80px rgba(40,25,15,0.14),
    0 0 0 1px rgba(0,0,0,0.06);

  --shadow-phone-hover:
    0 50px 100px rgba(40,25,15,0.24),
    0 0 0 1px rgba(0,0,0,0.06),
    0 0 0 8px var(--phone-frame),
    0 0 0 9px rgba(255,255,255,0.12);
}
```

**用法**：
- `--shadow-subtle`：默认卡片
- `--shadow-medium`：hover 抬起、模态、浮层
- `--shadow-strong`：手机壳常态
- `--shadow-phone-hover`：手机壳 hover 长出金属边（仅 APP Baseline 场景，本模板嵌入式手机壳**不用**）

---

## 字体（共用）

```css
:root {
  --font-sans: "PingFang SC", -apple-system, "SF Pro Display", "Helvetica Neue", system-ui, sans-serif;
  --font-mono: ui-monospace, "SFMono-Regular", "SF Mono", "JetBrains Mono", Menlo, Monaco, Consolas, "Liberation Mono", monospace;
}

body {
  font-family: var(--font-sans);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
```

**禁用**：Inter、Roboto、Arial、系统默认无中文回退。

**数字识别**：ID / 页码 / 日期 / 价格 / KPI / 计时类数字必须开启 `font-variant-numeric: tabular-nums slashed-zero`，并用 `font-feature-settings: "tnum" 1, "zero" 1` 兜底；普通正文和说明文字不要因为有数字就套 mono。

---

## z-index 层级（共用）

```css
:root {
  --z-base: 1;        /* 卡片内层叠 */
  --z-sticky: 10;     /* sticky nav、骨架进度条 */
  --z-overlay: 100;   /* 热点 pin、tooltip */
}
```

**禁止**写裸 `z-index: 99` `z-index: 999`。新组件需要新层级要先扩 token。

---

## 动效（共用）

```css
:root {
  --dur-base: 220ms;     /* 标准（hover、shadow、transform、卡片、tab 切换） */
  --dur-slow: 360ms;     /* 设备级（phone-mockup、L 类、进度条） */
  --ease-standard: cubic-bezier(0.4, 0, 0.2, 1);
}
```

**禁止**写裸 `transition: all 0.3s ease`。汇报场景动效要克制：默认用 `var(--dur-base) var(--ease-standard)`。

> 已删除 `--dur-instant` / `--dur-fast` / `--dur-slower` / `--ease-in` / `--ease-out` / `--ease-spring`(0 处消费)。如需"快"或"慢"语义，沿用 `--dur-base` / `--dur-slow` 二档，不再细分。

---

## 字重

| 用途 | 数值 |
|---|---|
| 大标题（h1/h2） | 700 |
| 卡片标题（h3） | 600 |
| 强调短语（part-label） | 600 |
| 正文 | 400 |
| 数据数字（stat-num） | 700-800 |

---

## 同类组件外形对齐规范

### F 类标签家族（F01-F04）

F 类**容器统一**（高/padding/圆角/display），**内容字号/字体可微调以补偿基线**：

| 维度 | 统一值 |
|---|---|
| 高度 | `22px` |
| 字号 | `12px` |
| padding | `0 10px` |
| 圆角 | `var(--radius-sm)` |
| line-height | `1` |
| box-sizing | `border-box` |
| display | `inline-flex` 居中 |

允许差异化的部分：
- F01 tag: 灰底（`rgba(0,0,0,0.055)`） + 字重 600
- F02 status-badge: 白底 + 实色描边（语义） + 6px 圆点
- F03 priority-tag: mono 字体 + 实色背景 + 字重 700；mono 基线偏上 1px → 字号降到 11px 或加 `transform: translateY(0.5px)` 补偿
- F04 new-tag: 橙底白字 + 字重 700；**不加 min-width**，靠 padding 自然撑开，避免 P0/P1/P2 形状偏方、P3 偏长

### 设备容器家族（H03/H04 phone-mockup / L01-L03 / L04）

6 个设备容器**外塑统一**，仅外形圆角/尺寸可差异化（语义：真实设备轮廓）：

| 维度 | 统一值 |
|---|---|
| `box-shadow` 常态 | `var(--shadow-strong)`（设备比卡片"重"） |
| hover transform | `translateY(-3px)` |
| hover 陰影 | 加深一档 |
| `transition` | `var(--dur-slow) var(--ease-standard)`（比卡片慢，更"实物感"）|
| 外壳颜色 | `var(--phone-frame)` 统一深灰，**禁止纯黑** |
| 内屏圆角 | 比外壳圆角小 12-14px（视觉嵌入感） |

### 卡片家族（C01-C03 / B04 / D01 / D06 / D08 / K05.plan-cell 等）

| 维度 | 统一值 |
|---|---|
| 背景 | `var(--bg-page)` 白底 |
| 圆角 | `var(--radius-xl)` |
| 阴影 | `var(--shadow-subtle)`（hover 升级 medium） |
| 描边 | **无**（白卡浮在 bg-warm 暖底上） |

允许差异化：padding、内部布局、列数。

**注 N 类提示块不属于卡片家族**，且自身分两组外形：
- 纯提示型(N01-N04)：`bg-warm` 暖底 + 实色描边(语义) + 12px 圆角，**无阴影、无 hover**，用于静态信息展示
- 行动型(N05/N06)：`bg-page` 白底 + `radius-xl` + `shadow-subtle` + hover 加深，沿用卡片家族外形，用于承载点击/选项链路

判断依据：组件是否需要承载交互按钮或选项链路。详见 design-principles §3 "N 类提示块(分两组外形)"。

### 卡片底色规则（B 方案：暖底页 + 白卡浮起）

页面 / section / component-preview 默认底色 = `var(--bg-warm)`，白卡片浮在上面靠阴影承载层级。**禁止**给白底卡再加 `border` 凑反差——阴影 + 暖底反差已经足够。

---

## Token 改动政策

| 改动 | 时机 | 同步范围 |
|---|---|---|
| 加新颜色变量 | 三套场景共同需要时 | 先改 `assets/tokens.css`，再更新本文档 |
| 改既有颜色值 | 视觉验证发现整体偏色，且全局生效更好 | `assets/tokens.css` |
| 改单个 hex 值 | **禁止**——要么进 token 要么不要这个值 | — |
| 临时局部覆盖 | 单页特殊场景，必须用内联 style，不污染全局 | 仅当前文件 |

**铁律**：HTML 文件里出现裸 hex 颜色值（除 `#fff`/`#000` 端点和锚点外）= 设计系统失败。审查时运行 `bash assets/validate-tokens.sh`。

---

