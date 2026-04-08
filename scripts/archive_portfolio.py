#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
持仓快照归档脚本
自动解析用户提供的持仓数据，生成标准格式的持仓快照文件
"""

import sys
import os
from datetime import datetime

def parse_portfolio_data(text: str) -> dict:
    """解析持仓数据"""
    lines = text.strip().split('\n')
    
    # 提取日期
    date = ""
    for line in lines[:5]:
        if line.strip().startswith('2026') or line.strip().startswith('2025'):
            date = line.strip().split()[0]
            break
    
    return {
        "date": date,
        "raw_data": text
    }

def generate_snapshot(date: str, raw_data: str) -> str:
    """生成持仓快照模板"""
    
    template = f"""# 持仓快照 - {date.replace('-', '年').replace('2026-', '2026年').replace('2025-', '2025年')}

> **记录时间**: {date}  
> **数据来源**: 用户截图

---

## 一、账户总览

| 指标 | 数值 | 目标 | 状态 |
|------|------|------|------|
| 总资产 | ___万 | - | - |
| 总市值 | ___万 | - | - |
| 净资产 | ___万 | - | - |
| 总负债 | ___万 | ≤20万 | ❌/✅ |
| 仓位 | ___% | ≤130% | ❌/✅ |
| 维持担保比例 | ___% | ≥280% | ❌/✅ |
| 可用现金 | ___元 | ≥5万 | ❌/✅ |
| 当日参考盈亏 | ___元 (___%) | - | - |

---

## 二、持仓明细

| 股票名称 | 市值 | 持仓数量 | 成本价 | 现价 | 累计盈亏 | 盈亏比例 | 当日涨跌 |
|----------|------|----------|--------|------|----------|----------|----------|
| ___ | ___万 | ___股 | ___.__ | ___.__ | ___ | ___% | ___% |

---

## 三、持仓分析

### 盈利股票
| 股票 | 盈利金额 | 盈亏比例 | 评价 |
|------|----------|----------|------|
| ___ | ___ | ___% | ___ |

### 亏损股票
| 股票 | 亏损金额 | 盈亏比例 | 风险等级 |
|------|----------|----------|----------|
| ___ | ___ | ___% | 🔴/🟡/🟢 |

---

## 四、风险提示

### 🔴 高风险项
- 

### 🟡 中风险项
- 

---

## 五、铁律对照

| 铁律 | 规则 | 执行率 |
|------|------|--------|
| 止损铁律 | 单票亏损≥-10%强制清仓 | ___% |
| 仓位铁律 | 总仓位≤130% | ___% |
| 频率铁律 | 每日交易≤5笔 | ___% |

---

*请补充完整数据后归档。*
"""
    
    return template

def main():
    if len(sys.argv) < 2:
        print("用法: python archive_portfolio.py '持仓数据文本'")
        return
    
    text = sys.argv[1]
    data = parse_portfolio_data(text)
    
    if not data["date"]:
        print("错误: 无法解析日期，请确保数据包含YYYY-MM-DD格式日期")
        return
    
    date = data["date"]
    year = date.split('-')[0]
    month = date.split('-')[1]
    
    # 生成模板
    snapshot = generate_snapshot(date, data["raw_data"])
    
    # 确定输出路径
    output_dir = f"~/.openclaw/workspace/投资档案/持仓数据/{year}-{month}/"
    output_file = f"{date}_持仓快照.md"
    
    # 创建目录
    os.makedirs(os.path.expanduser(output_dir), exist_ok=True)
    
    # 写入文件
    output_path = os.path.expanduser(output_dir + output_file)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(snapshot)
    
    print(f"✅ 持仓快照模板已生成: {output_path}")
    print("⚠️  请补充完整数据后保存")

if __name__ == "__main__":
    main()
