# HTML 模板系统 · 88 组件速查表

> **本文件是组件速查 + 设计 token 政策速查**。
> 完整资产路由见 `SKILL.md`,4 阶段工作流见 `workflow.md`,设计原则见 `docs/design-principles.md`,token 字典见 `docs/design-tokens.md`。
>
> 决策树(选哪个骨架)在 `workflow.md` Phase 0,不在本文件重复。

---

## 编号速查表（88 个组件）

| 编号 | 名称 | 用途 |
|---|---|---|
| **A · 基础排版** | | |
| A01 | part-label | h2 上方小标签（核心结论 / 方案对比） |
| A02 | lead | h2 下方副标题段落 |
| A03 | bullets | 橙色圆点要点列表 |
| A04 | numbered-list | 圆形编号步骤列表 |
| A05 | quote | 引用块（金句/原话） |
| A06 | summary-grid | **核心判断列表**（圆形序号+标签+长说明+底部金句，PPT 概览页高频） |
| A07 | source-cite | 带出处的引用块（引用主体 + 来源元数据 + 可选链接） |
| **B · 数据展示** | | |
| B01 | stat-row | 3-4 个并列大数字 |
| B02 | stat-row.compact | 4+ 个紧凑数字 |
| B03 | stat-trend | 数字 + 涨跌箭头 |
| B04 | kpi-grid | 4-6 个 KPI 网格卡 |
| B05 | metric-card | 单 KPI 大卡（仪式感） |
| B06 | metric-comparison | 同环比三栏对比 |
| B07 | progress-stat | 多指标达成率进度条 |
| B08 | highlight | 核心观点橙底框 |
| B09 | brand-grid | **品牌/对标卡组**（4 列紧凑，列对标产品/竞品/参考生态） |
| B10 | metric-versus | 方案 A / B 或改造前后并列大数对比（底部变化摘要，无居中 VS） |
| **C · 卡片与对比** | | |
| C01 | card-row | 三列卡片 |
| C02 | card-row-2 | 两列大卡（容纳长内容，标题默认带圆点） |
| C03 | card-row-4 | 四列小卡（紧凑要点） |
| C04 | vs-row | 现状/未来对比 |
| C05 | decision-row | 两概念对立判断 |
| C06 | constraint | 论点块（标题+说明+结论） |
| C07 | pros-cons | 利弊对比（绿✓红✗） |
| C08 | grid-2x2 | 四象限矩阵（主象限带浅橙底 + 优先角标） |
| C09 | axis-matrix | 带轴标签矩阵（概率×影响、成本×价值等；纵轴文字不旋转） |
| C10 | diagnosis-card | **问题诊断卡**（现象→根因→影响→机会，解释为什么要做） |
| **D · 流程与时间** | | |
| D01 | numbered-steps | 横向编号步骤 |
| D02 | process-flow | 流程箭头图 |
| D03 | timeline-vertical | 垂直时间线（含描述） |
| D04 | timeline-horizontal | 横向时间线（紧凑） |
| D05 | milestone | 里程碑表（带状态） |
| D06 | layer | 三层结构 |
| D07 | story-split | **双栏映射叙事**（左类比+右本体，并行讲故事） |
| D08 | transition-cards | **前后转化三卡**（lab+灰 from→橙 to，3 组对比） |
| D09 | event-timeline | 外部事件 × 内部动作对照时间轴 |
| D10 | roadmap-swimlane | **路线图泳道**（多团队/多模块并行推进计划） |
| **E · 表格** | | |
| E01 | team-table | 团队/阶段表（浅表头） |
| E02 | data-table | 数据表（深表头+斑马+涨跌） |
| E03 | coverage-matrix | **覆盖矩阵**（横阶段×纵时代，✓/—语义对比，地图感） |
| E04 | option-score-table | **方案评分矩阵**（多方案×多维度，推荐项高亮） |
| **F · 标签与状态** | | |
| F01 | tag | 基础标签 |
| F02 | status-badge | 状态徽章（5 种状态，无描边填充标签） |
| F03 | priority-tag | P0-P3 优先级 |
| F04 | new-tag | "新"/"扩编"小标 |
| **N · 提示块** | | |
| N01 | callout-tip | 建议（蓝） |
| N02 | callout-summary | 章节小结（橙） |
| N03 | callout-warning | 注意警告（黄） |
| N04 | callout-danger | 危险/禁止（红） |
| N05 | callout-tldr | 段落级一句话结论横幅（左侧 icon） |
| N06 | decision-ask | **决策请求卡**（推荐结论、影响范围、资源、截止时间） |
| **H · 媒体嵌入** | | |
| H01 | screenshot-card | 截图卡（主推）：圆角 + 阴影 + caption |
| H02 | screenshot-row | 多张截图横排（2-4 张步骤/对比） |
| H03 | phone-mockup | 手机壳容器（320×692，纯结构） |
| H04 | phone-mockup-row | 手机壳横排（容器，3 张并排 + label） |
| H05 | chart-placeholder | 图表占位框 |
| H06 | horizontal-bar | 简单横条数据图（投票/调研结果） |
| H07 | hotspot-pin | APP 原型热点标注（数字点 + 标签） |
| **L · 设备/窗口容器** | | |
| L01 | browser-window | 浏览器窗口（macOS chrome + URL 栏） |
| L02 | macbook-frame | MacBook 容器（屏幕 + 银色底座） |
| L03 | tablet-mockup | 平板容器（iPad 风格，竖横可切） |
| L04 | iframe-embed | ⭐ **子文件嵌入容器**（H03/H04 手机壳里的内容做成独立 HTML 用 iframe 引入,改子文件不污染主页） |
| **I · 布局结构** | | |
| I01 | split-1-1 | 左右等分 |
| I02 | split-1-2 | 左 1 右 2 |
| I03 | split-2-1 | 左 2 右 1 |
| I04 | hero-section | Hero 区（橙底+标题+CTA） |
| I05 | section-header | 章节标题（数字+标题） |
| I06 | section-wrap | **智能间距容器** ⭐ 解决多组件混排节奏问题 |
| **X · 按钮与代码** | | |
| X01 | cta-button | 橙色主按钮 |
| X02 | ghost-button | 透明次按钮 |
| X03 | code-block | 深底代码块 |
| X04 | inline-code | 行内代码 |
| **K · PPT 专属** | | |
| K01 | page-number | 精确页码（长 deck，与 K02 二选一） |
| K02 | progress-dots | 章节进度（短 deck，与 K01 二选一） |
| K03 | chapter-divider | 章节分隔整页 |
| K04 | hero-quote | 大金句整页（深底） |
| K05 | plan-summary | **方案总结页**（四象限：方案/节点/资源/风险，PPT 收尾） |
| **M · 对话演示** | | ⭐ 模拟用户与 AI 对话的 demo 场景专用 |
| M01 | chat-stage | **对话总容器**（白底 + 滚动条美化 + max-width 540） |
| M02 | chat-bubble | **双向气泡**（用户右橙 / AI 左灰，无头像，位置+颜色+圆角承载身份） |
| M03 | chat-choice | **车型选择式选项卡**（服务名称 + 使用场景 + 右侧价格，高亮推荐项） |
| M04 | chat-divider | **场景分隔**（"两小时后" / "第二天" 切换） |
| M05 | chat-card-inline | **对话内嵌业务卡**（状态徽章 + 路由 + meta + 可选 CTA） |
| M06 | context-chips | **AI 信号 chip**（AI 检测到的位置/时间/历史/日程） |
| M07 | reset-btn | **圆形重置按钮**（22px，卡片右上角，重置 demo 状态） |
| M08 | typing-indicator | **AI 输入中**（三点跳动气泡，chat 内裸露） |
| **P · 占位状态** | | |
| P01 | empty-state | **空状态**（圆形图标 + 标题 + 描述 + 可选 CTA） |
| P02 | loading-state | **加载中**（spinner 旋转 + 描述） |
| P03 | error-state | **出错**（语义色突出，必须告知下一步） |

**编号规则**：A-P 共 14 大类（88 个组件），编号在每类内递增。**编号一旦定下永不变**，新组件只能在每组末尾追加（如 A06、L04、M08）。

**修饰类与 utility**：
- `.bullets-dash`(短横线 marker，配 A03 .bullets 用)
- `.expand-section` + `.is-open`(展开动画 utility，opacity + transform 0.28s ease)

---

## 多组件混排间距规则

每个组件自己定义了基础 margin（12-24px），但缺乏「语义级节奏」。当一个 section 里混 4-5 个组件时：

**默认推荐：用 I06 `.section-wrap` 包裹一组组件，间距自动管理**

```html
<section class="slide">
  <div class="section-wrap">
    <div class="part-label">核心结论</div>     <!-- 上一行到这里 0 -->
    <h2>本周关键指标</h2>                       <!-- ↑ 12px（紧凑：part-label 到 h2） -->
    <p class="lead">三个方向均超预期</p>         <!-- ↑ 12px（紧凑：h2 到 lead） -->
    <div class="stat-row">...</div>             <!-- ↑ 24px（标准：组件之间） -->
    <div class="callout callout-tip">...</div>  <!-- ↑ 24px -->
    <h2>下一章节</h2>                           <!-- ↑ 48px（章节感：上一组件到新 h2） -->
    <ul class="bullets">...</ul>                <!-- ↑ 12px（紧凑：h2 到组件） -->
  </div>
</section>
```

**间距四档**（向下越大）：

| 档位 | 数值 | 触发场景 | 手动 utility |
|---|---|---|---|
| 紧凑 | 12px | part-label→h2 / h2→lead / lead→p / h3→p | `.gap-tight` |
| 标准 | 24px | 组件之间默认（如 stat-row→card-row） | `.gap-normal` |
| 章节切换 | 48px | 上一组件→新 h2（自动识别） | `.gap-loose` |
| section 切 | 96px | 大主题切换（手动加） | `.gap-section` |

**AI 生成时的指令**：
- 默认就是「请把这一节用 section-wrap 包起来」
- 需要更明显的章节感：在某组件加 `class="gap-loose"`
- 需要内容紧贴：在某组件加 `class="gap-tight"`

**容器系列总览**：
- 手机端容器：H03 phone-mockup（单）/ H04 phone-mockup-row（横排）
- 桌面端容器：L01 browser-window（浏览器）/ L02 macbook-frame（MacBook 桌面 app）
- 平板容器：L03 tablet-mockup
- 整页 APP 原型：走「assets/骨架-APP原型展示.html」（更完整 390×844 + hover 长金属边）

容器组件是**纯结构**，里面填什么由你定。AI 接到"用 L01 容器画 dashboard"时知道在浏览器尺寸下作图。

---

## ⚠️ 核心心智差异：纵向 vs 横向（必读）

**同一份 markdown 转两种骨架，处理方式完全不同**：

| 维度 | 纵向汇报 | 横向 PPT |
|---|---|---|
| 内容呈现 | **保留全部正文**——段落、论证、例证、数据、过渡句一字不漏 | **必须做提炼**——只留核心观点，正文细节交给现场口头讲 |
| 阅读心智 | 老板自己读，依赖文字逻辑链 | 现场讲，幻灯片是"提示卡"，听众靠耳朵接收 |
| 信息密度 | 高（每 section 数百字正常） | 极低（每页 ≤ 50 字，超过就拆页） |
| AI 转换动作 | 段落 → bullets/constraint/卡片，**不删内容** | 长段落 → 一句话核心观点，**主动砍 70%+ 文字** |

**给 AI 转 PPT 时的关键约束**：
- 一段 200 字论述 → 抽成 1 句核心判断 + 2-3 个支撑 bullets
- 内容超出单页 → **拆成多页**（章节分隔 + 多张幻灯片），不要塞满
- 数据 → 一页一个 KPI，不要把 6 个数字挤进一张 stat-row
- 引用/金句 → 单独一整页（hero-quote 组件），独享视觉空间
- 段落型完整论证 → 这是纵向骨架的活，不要硬塞进 PPT

**AI 必须在转换前确认**：如果 markdown 太长且要转 PPT，先问"提炼到多少页"或"哪些是要现场讲、哪些是骨架自带"。

---

## 设计 Token 改动政策

**何时可以改 token**：

| 场景 | 改法 | 同步范围 |
|---|---|---|
| 加新颜色/字号/间距变量 | 三套场景都需要时，先加进 `assets/tokens.css`，再更新 `docs/design-tokens.md` 说明 | `assets/tokens.css` + 文档 |
| 改既有 token 数值 | 视觉验证发现整体偏色/字小/间距不舒服时 | `assets/tokens.css` |
| 单个文件局部覆盖 | 当前文件特殊场景 | 仅当前文件，用内联 `style=` |

**铁律**：
- HTML 文件里出现裸 hex 颜色值 = 设计系统失败。审查时跑 `bash assets/validate-tokens.sh`，裸色值应只集中在 `assets/tokens.css`。
- 同名 token 只有一个物理定义；字号 scale 通过 `body.scope-deck` / `body.scope-doc` 做场景重定向。

---

## 系统边界(明确不做的事)

- ❌ Markdown → HTML 自动转换器(先有模板,转换器是后续话题)
- ❌ Chart.js 数据看板集成(10% 场景,视真实需求决定)
- ❌ 多主题切换 / 深色模式(只做一套稳定浅色,深色仅用于关键过渡页)
- ❌ 把 88 组件拆成 88 个独立 React 文件(当前"一个 HTML 全展示"是对的——画廊不是 npm 包)
- ❌ 引入 build step / Tailwind / Sass(零依赖单文件是核心特性)

---

## 已知不在范围的场景

| 场景 | 处理方式 |
|---|---|
| 数据看板(多张 chart 并排) | 暂时按需手写,未来视真实需求评估 |
| 落地页 / 营销页 / 单页应用 | 走通用前端工具链,不在本模板系统范围 |
| 创意定制型 PPT(每张独特设计) | 走单页定制设计,本系统聚焦的是"可复用的统一语言" |
| 长文档导出 PDF | 用 Chrome 打印 PDF,本模板的 `@media print` 已处理隐藏元素 |
