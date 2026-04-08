#!/bin/bash
# Investment Workflow Skill 安装脚本

echo "=========================================="
echo "  投资档案管理工作流Skill - 安装"
echo "=========================================="
echo ""

SKILL_DIR="$HOME/.openclaw/workspace/skills/investment-workflow"

# 检查Skill目录
if [ -d "$SKILL_DIR" ]; then
    echo "⚠️  Skill已存在，是否覆盖? (y/n)"
    read confirm
    if [ "$confirm" != "y" ]; then
        echo "安装已取消"
        exit 0
    fi
fi

# 创建目录结构
echo "📁 创建目录结构..."
mkdir -p "$SKILL_DIR/references"
mkdir -p "$SKILL_DIR/scripts"
mkdir -p "$SKILL_DIR/assets"

# 检查必要文件
echo ""
echo "📋 检查文件..."

required_files=(
    "SKILL.md"
    "references/naming-standards.md"
    "references/archive-structure.md"
    "references/report-standards.md"
    "scripts/archive_trading.py"
    "scripts/archive_portfolio.py"
    "scripts/generate_report.py"
    "assets/trading_template.md"
    "assets/portfolio_template.md"
    "assets/report_template.md"
)

all_found=true
for file in "${required_files[@]}"; do
    if [ -f "$SKILL_DIR/$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ $file (缺失)"
        all_found=false
    fi
done

if [ "$all_found" = true ]; then
    echo ""
    echo "✅ 所有文件检查通过!"
    echo ""
    echo "=========================================="
    echo "  ✅ 安装完成！"
    echo "=========================================="
    echo ""
    echo "📖 使用方法："
    echo "  1. 发送交易记录 → 自动归档分析"
    echo "  2. 发送持仓快照 → 自动归档分析"
    echo "  3. 输入'生成复盘' → 生成复盘报告"
    echo "  4. 输入'跟踪执行' → 跟踪计划执行"
    echo ""
    echo "📁 文件位置："
    echo "  $SKILL_DIR"
    echo ""
else
    echo ""
    echo "❌ 部分文件缺失，请重新安装"
    exit 1
fi