#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
复盘报告生成脚本
读取当日交易记录和持仓快照，生成标准复盘报告
"""

import sys
import os
from datetime import datetime, timedelta

def check_data_exists(date: str) -> dict:
    """检查数据完整性"""
    year = date.split('-')[0]
    month = date.split('-')[1]
    
    trading_file = f"~/.openclaw/workspace/投资档案/交易记录/{year}年/{month}月/{date}_交易记录.md"
    portfolio_file = f"~/.openclaw/workspace/投资档案/持仓数据/{year}-{month}/{date}_持仓快照.md"
    
    trading_exists = os.path.exists(os.path.expanduser(trading_file))
    portfolio_exists = os.path.exists(os.path.expanduser(portfolio_file))
    
    return {
        "trading": trading_exists,
        "portfolio": portfolio_exists,
        "trading_path": trading_file,
        "portfolio_path": portfolio_file
    }

def generate_report_template(date: str) -> str:
    """生成复盘报告模板"""
    
    report = f"""# {date.replace('-', '年').replace('2026-', '2026年').replace('2025-', '2025年')}复盘报告

> **复盘日期**: {date}  
> **生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}  
> **复盘人**: 白圭（AI投资助手）

---

## 一、当日市场表现

### 大盘概况
- **市场环境**: ___
- **整体氛围**: ___

### 账户表现
| 指标 | 数值 | 评价 |
|------|------|------|
| 当日参考盈亏 | ___元 (___%) | 🔴/🟡/🟢 |
| 总资产 | ___万 | - |
| 担保比例 | ___% | 🔴/🟡/🟢 |

---

## 二、交易行为复盘

### 交易统计
| 项目 | 数据 | 评价 |
|------|------|------|
| 总交易笔数 | ___笔 | ___ |
| AI自动交易 | ___% | ___ |
| 手动交易 | ___% | ___ |

### T+0操作分析
| 标的 | 操作 | 结果 | 评价 |
|------|------|------|------|
| ___ | ___ | ___ | ___ |

---

## 三、持仓盈亏分析

### 当日盈亏排行
| 股票 | 当日盈亏 | 涨跌幅 | 原因分析 |
|------|----------|--------|----------|
| ___ | ___ | ___% | ___ |

### 主要盈亏源
- 

---

## 四、计划执行检查

### 前日计划 vs 实际执行

| 计划 | 实际执行 | 完成度 |
|------|----------|--------|
| ___ | ___ | ___% |

**执行评价**: 🔴/🟡/🟢 ___%

### 未执行原因分析
1. 

---

## 五、风险控制评估

### 关键风险指标
| 指标 | 数值 | 警戒线 | 状态 |
|------|------|--------|------|
| 担保比例 | ___% | 250% | 🔴/🟡/🟢 |
| 仓位 | ___% | 130% | 🔴/🟡/🟢 |
| 现金 | ___元 | 50,000元 | 🔴/🟡/🟢 |

### 止损铁律检查
| 股票 | 亏损比例 | 是否执行止损 | 合规性 |
|------|----------|--------------|--------|
| ___ | ___% | ✅/❌ | 🔴/🟢 |

**风控评分**: ___/100

---

## 六、情绪与心理复盘

### 当日情绪曲线
| 时段 | 情绪状态 | 行为表现 |
|------|----------|----------|
| 09:30 | ___ | ___ |
| 11:30 | ___ | ___ |
| 15:00 | ___ | ___ |

### 心理偏差识别
1. 

---

## 七、经验教训总结

### ✅ 做得好的地方
1. 

### ❌ 做得差的地方
1. 

### 💡 核心教训
> ___

---

## 八、改进措施

### 立即执行
- [ ] ___

### 规则调整
- 

---

## 九、下周计划

- [ ] ___

---

## 十、复盘评分

| 维度 | 得分 | 满分 | 说明 |
|------|------|------|------|
| 计划执行 | ___ | 20 | ___ |
| 风险控制 | ___ | 20 | ___ |
| 止损执行 | ___ | 20 | ___ |
| 情绪管理 | ___ | 20 | ___ |
| 交易纪律 | ___ | 20 | ___ |
| **总分** | **___** | **100** | 🔴/🟡/🟢 |

---

*复盘完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}*
*下次复盘: ___*
"""
    
    return report

def main():
    if len(sys.argv) < 2:
        # 默认生成今日复盘
        date = datetime.now().strftime('%Y-%m-%d')
    else:
        date = sys.argv[1]
    
    # 检查数据完整性
    status = check_data_exists(date)
    
    print(f"📊 检查 {date} 数据完整性:")
    print(f"  交易记录: {'✅ 已存在' if status['trading'] else '❌ 缺失'}")
    print(f"  持仓快照: {'✅ 已存在' if status['portfolio'] else '❌ 缺失'}")
    
    if not status['trading'] and not status['portfolio']:
        print("\n⚠️  数据不完整，无法生成复盘报告")
        print("请确保已发送当日的交易记录和持仓数据")
        return
    
    # 生成复盘报告
    report = generate_report_template(date)
    
    # 确定输出路径
    output_dir = "~/.openclaw/workspace/投资档案/分析研究/复盘报告/"
    output_file = f"{date}_复盘报告.md"
    
    os.makedirs(os.path.expanduser(output_dir), exist_ok=True)
    
    output_path = os.path.expanduser(output_dir + output_file)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ 复盘报告已生成: {output_path}")
    
    if not status['trading'] or not status['portfolio']:
        print("⚠️  注意: 部分数据缺失，请补充后完善报告")

if __name__ == "__main__":
    main()
