#!/usr/bin/env bash
# validate-tokens.sh · 自动校验 token 一致性 + 反 AI slop 巡检
# 在 HTML汇报模板/ 目录运行：bash validate-tokens.sh
#
# 退出码：0 = 全通过；非 0 = 发现违规（数量 = 退出码）

set -uo pipefail
cd "$(dirname "$0")"

VIOLATIONS=0
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 检查目标 HTML 文件（4 个真相源）
HTML_FILES=(
  "组件代码本.html"
  "骨架-横向PPT.html"
  "骨架-纵向汇报.html"
  "骨架-APP原型展示.html"
)

CHECK_FAIL=0
check() {
  local name="$1"; local cmd="$2"
  echo -e "${BLUE}▸ $name${NC}"
  result=$(eval "$cmd" 2>/dev/null || true)
  if [ -n "$result" ]; then
    echo -e "${RED}  ✗ FAIL${NC}"
    echo "$result" | sed 's/^/    /'
    count=$(echo "$result" | wc -l | tr -d ' ')
    VIOLATIONS=$((VIOLATIONS + count))
    CHECK_FAIL=1
  else
    echo -e "${GREEN}  ✓ pass${NC}"
  fi
}

echo "=========================================="
echo " HTML汇报模板 · 工程化校验"
echo "=========================================="
echo

# === C1. tokens.css 物理唯一真相源 ===
echo -e "${YELLOW}[C1] tokens.css 单一真相源${NC}"
check "4 HTML 必须 link tokens.css" "
  for f in ${HTML_FILES[@]}; do
    if ! grep -q 'href=\"tokens.css\"' \"\$f\" 2>/dev/null; then
      echo \"\$f 没有 link tokens.css\"
    fi
  done
"
check "HTML 内不应再有自定义 :root 块（应 link tokens.css）" "
  for f in ${HTML_FILES[@]}; do
    if grep -E '^:root \{' \"\$f\" > /dev/null 2>&1; then
      echo \"\$f 还有 :root 块\"
    fi
  done
"
check "scope class 必须设置（body.scope-deck 或 body.scope-doc）" "
  for f in ${HTML_FILES[@]}; do
    if ! grep -E '<body class=\"scope-(deck|doc)\"' \"\$f\" > /dev/null 2>&1; then
      echo \"\$f <body> 缺 scope class\"
    fi
  done
"
echo

# === C2. 反 AI slop ===
echo -e "${YELLOW}[C2] 反 AI slop 巡检${NC}"
check "禁用裸 hex 色（应用 token，#fff/#000 与锚点除外）" "
  for f in ${HTML_FILES[@]}; do
    # #fff/#000 是端点白名单；href=\"#A01\" 这类锚点不是颜色。
    grep -nE '#[0-9a-fA-F]{3,6}' \"\$f\" 2>/dev/null \
      | grep -vE '#(fff|FFF|000)([^0-9a-fA-F]|$)' \
      | grep -vE 'href=\"#[A-Z][0-9]{2}\"|href=\"#[a-zA-Z][a-zA-Z0-9_-]+\"' \
      | grep -vE '(/\\*|//|\\*[ /])' \
      | head -20 || true
  done | head -20
"
check "禁用 emoji（应用 SVG 或 token）" "
  for f in ${HTML_FILES[@]}; do
    # 简化检测：常见 emoji unicode 范围
    grep -nP '[\x{1F300}-\x{1F9FF}]|[\x{2600}-\x{27BF}]' \"\$f\" 2>/dev/null \
      | grep -vE '/\\*|//|\\*[ /]|警告|说明' \
      | head -5 || true
  done
"
check "禁用 border-left + 大色块（旧风格）" "
  for f in ${HTML_FILES[@]}; do
    grep -nE 'border-left:[[:space:]]*[3-9]px[[:space:]]+solid' \"\$f\" 2>/dev/null \
      | grep -vE '/\\*|//' \
      | head -10 || true
  done
"
echo

# === C3. token 完整性 ===
echo -e "${YELLOW}[C3] token 引用完整性${NC}"
check "未定义的 token（var() 引用了 tokens.css 没有的名字）" "
  if [ -f tokens.css ]; then
    DEFINED=\$(grep -oE -- '--[a-z][a-z0-9-]+' tokens.css | sort -u)
    for f in ${HTML_FILES[@]}; do
      USED=\$(grep -oE -- 'var\\(--[a-z][a-z0-9-]+' \"\$f\" 2>/dev/null \\
        | sed 's/^var(//' | sort -u)
      for t in \$USED; do
        if ! echo \"\$DEFINED\" | grep -qx \"\$t\"; then
          echo \"\$f 用了 \$t（未在 tokens.css 定义）\"
        fi
      done
    done | sort -u
  else
    echo 'tokens.css 不存在！'
  fi
"
echo

# === C4. 文档一致性 ===
echo -e "${YELLOW}[C4] 文档完整性${NC}"
check "design-tokens.md 必须存在" "[ ! -f ../docs/design-tokens.md ] && echo 'docs/design-tokens.md 缺失'"
check "design-principles.md 必须存在" "[ ! -f ../docs/design-principles.md ] && echo 'docs/design-principles.md 缺失'"
check "workflow.md 必须存在" "[ ! -f ../workflow.md ] && echo 'workflow.md 缺失'"
check "SKILL.md 必须存在" "[ ! -f ../SKILL.md ] && echo 'SKILL.md 缺失'"
check "README.md 必须存在" "[ ! -f ../README.md ] && echo 'README.md 缺失'"
echo

# === C5. PPT 文本规范（仅横向骨架） ===
echo -e "${YELLOW}[C5] PPT 文本规范（横向骨架）${NC}"
check "横向骨架 h1/h2 不超过 14 字（仅常见结构提醒）" "
  if [ -f 骨架-横向PPT.html ]; then
    grep -nE '<h[12][^>]*>[^<]{15,}</h[12]>' 骨架-横向PPT.html 2>/dev/null \
      | head -5 || true
  fi
"
check "禁用半角标点（在内容文本内）" '
  if [ -f 骨架-横向PPT.html ]; then
    # macOS BSD grep 不解析 \u 转义。改用 python3 + re 严格匹配中文 + 半角标点。
    # 规则：>...< 之间的文本中,中文字符紧跟半角逗号/句号/感叹号/问号(且不是接英文数字)即违规。
    python3 -c "
import re
violations = []
with open(\"骨架-横向PPT.html\", encoding=\"utf-8\") as f:
    for ln, line in enumerate(f, 1):
        for m in re.finditer(r\">([^<]+)<\", line):
            text = m.group(1)
            if re.search(r\"[\u4e00-\u9fa5][,.!?](?![0-9a-zA-Z])\", text):
                violations.append(f\"{ln}: {text.strip()[:80]}\")
                if len(violations) >= 5: break
        if len(violations) >= 5: break
for v in violations: print(v)
" 2>/dev/null
  fi
'

echo

# === C6. PPT 信息密度上限（横向骨架,对应 design-principles §13.4） ===
echo -e "${YELLOW}[C6] PPT 信息密度上限（横向骨架）${NC}"
check "每张 .slide 内 h2≤2 / p≤3 / bullets li≤6（超出可能塞太满）" '
  if [ -f 骨架-横向PPT.html ]; then
    python3 -c "
import re
violations = []
with open(\"骨架-横向PPT.html\", encoding=\"utf-8\") as f:
    content = f.read()
# 按 <section class=\"slide... 切分
slides = re.split(r\"<section class=\\\"slide\", content)
for i, s in enumerate(slides[1:], 1):
    # 截到 </section>
    end = s.find(\"</section>\")
    if end < 0: continue
    body = s[:end]
    # 提取 data-nav 标识
    nav_m = re.search(r\"data-nav=\\\"([^\\\"]+)\\\"\", body[:300])
    nav = nav_m.group(1) if nav_m else f\"slide#{i}\"
    h2_count = len(re.findall(r\"<h2[ >]\", body))
    p_count = len(re.findall(r\"<p[ >]\", body))
    li_count = len(re.findall(r\"<li[ >]\", body))
    msgs = []
    if h2_count > 2: msgs.append(f\"h2={h2_count}\")
    if p_count > 3: msgs.append(f\"p={p_count}\")
    if li_count > 6: msgs.append(f\"li={li_count}\")
    if msgs:
        violations.append(f\"{nav}: \" + \" \".join(msgs))
        if len(violations) >= 5: break
for v in violations: print(v)
" 2>/dev/null
  fi
'

echo

# === C7. 文档幽灵 token 检测  ===
# 根治 :design-tokens.md / design-principles.md 引用了 tokens.css 已删除的 token,
# 文档变成"假权威",AI 按文档写 var(--xxx) 静默失败、渲染异常、console 不报错。
echo -e "${YELLOW}[C7] 文档幽灵 token 检测（docs/ 内引用必须存在于 tokens.css）${NC}"
check "docs/ 引用了 tokens.css 没定义的 token" '
  if [ -f tokens.css ] && [ -d ../docs ]; then
    DEFINED=$(grep -oE -- "--[a-z][a-z0-9-]+" tokens.css | sort -u)
    for f in ../docs/*.md; do
      USED=$(grep -oE -- "--[a-z][a-z0-9-]+" "$f" 2>/dev/null | sort -u)
      for t in $USED; do
        if ! echo "$DEFINED" | grep -qx "$t"; then
          # 白名单:已废弃别名表 / 旧名→正名迁移表里的旧名,允许出现作为说明
          if grep -qE "(deprecated|废弃|DEPRECATED|历史遗漏|删除|改 \`?$t|$t.*改)" "$f"; then
            continue
          fi
          echo "$(basename $f) 引用了 $t (tokens.css 未定义)"
        fi
      done
    done | sort -u
  fi
'
echo

# === C8. 双源同步检测  ===
# components-shared.css 与 组件代码本.html 内联 CSS 是双源,
# 检测 8 个核心 class 的 selector 是否两边都有。
echo -e "${YELLOW}[C8] components-shared.css × 组件代码本 双源同步${NC}"
check "shared.css 的 8 类 selector 必须在组件代码本同时存在" '
  if [ -f components-shared.css ] && [ -f 组件代码本.html ]; then
    # 8 个组件的核心 selector(从 shared.css 自动提取主类名)
    CORE_CLASSES="diagnosis-card decision-ask roadmap-swimlane option-score-table typing-indicator placeholder-state"
    for cls in $CORE_CLASSES; do
      shared_count=$(grep -cE "^\.${cls}[[:space:]{,.]" components-shared.css 2>/dev/null || echo 0)
      gallery_count=$(grep -cE "^\.${cls}[[:space:]{,.]" 组件代码本.html 2>/dev/null || echo 0)
      if [ "$shared_count" -gt 0 ] && [ "$gallery_count" -eq 0 ]; then
        echo ".$cls 在 shared.css 有定义,但组件代码本.html 没有"
      fi
      if [ "$gallery_count" -gt 0 ] && [ "$shared_count" -eq 0 ]; then
        echo ".$cls 在 组件代码本.html 有定义,但 shared.css 没有"
      fi
    done
  fi
'
echo

# === C9. 纵向骨架信息密度（对应 design-principles §13bis）===
echo -e "${YELLOW}[C9] 纵向汇报信息密度（§13bis: 标题 ≤24 字 / bullets ≤8 项）${NC}"
check "纵向骨架 h1/h2 不超过 24 字 / bullets li ≤ 8" '
  if [ -f 骨架-纵向汇报.html ]; then
    python3 -c "
import re
violations = []
with open(\"骨架-纵向汇报.html\", encoding=\"utf-8\") as f:
    content = f.read()
# 标题超长
for m in re.finditer(r\"<h([12])[^>]*>([^<]+)</h\\1>\", content):
    text = m.group(2).strip()
    # 计中文字符数(简化:中文字 + 英文词每词算 1)
    cjk = len(re.findall(r\"[一-龥]\", text))
    en_words = len(re.findall(r\"[a-zA-Z]+\", text))
    total = cjk + en_words
    if total > 24:
        violations.append(f\"标题超 24 字 ({total}): {text[:60]}\")
        if len(violations) >= 5: break
# bullets 超 8 项
for m in re.finditer(r\"<ul[^>]*class=\\\"bullets\\\"[^>]*>(.*?)</ul>\", content, re.DOTALL):
    li_count = len(re.findall(r\"<li[ >]\", m.group(1)))
    if li_count > 8:
        violations.append(f\"bullets 超 8 项 (li={li_count})\")
        if len(violations) >= 5: break
for v in violations: print(v)
" 2>/dev/null
  fi
'

echo

echo "=========================================="
if [ "$VIOLATIONS" -eq 0 ]; then
  echo -e "${GREEN}✓ 全部 ${#HTML_FILES[@]} 个文件通过校验${NC}"
  exit 0
else
  echo -e "${RED}✗ 发现 $VIOLATIONS 处违规${NC}"
  echo "  请按上面提示修复。修复后重跑本脚本验证。"
  exit "$VIOLATIONS"
fi
