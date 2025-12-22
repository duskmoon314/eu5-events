## ireland.20 凯尔特传统改革与教会

**时间范围**：无特定起止日期（全局事件），触发概率取决于游戏机制。

**触发条件**：
- 国家宗教属于基督教组（`religion.group = religion_group:christian`）。
- 宫廷语言**不是**礼仪语言（`NOT = { court_language = liturgical_language }`）。
- 已实施政府改革“凯尔特传统”（`has_reform = government_reform:celtic_traditions_reform`）。

**关键效果**：
- **选项 A (ireland.20.a)**：
  - 社会思潮变化：向“传统主义 vs 创新”的**传统主义**方向移动（`societal_value_move_to_left`）。
  - 移除政府改革“凯尔特传统”（`remove_reform = government_reform:celtic_traditions_reform`）。
- **选项 B (ireland.20.b)**：
  - 国库支出：支付相当于**6个月**贸易与税收总收入的金币（`multiply = -6`）。
  - 向**教士阶层**转移相当于**6个月**贸易与税收总收入的金币（`multiply = 6`）。
- **选项 C (ireland.20.c)**：
  - 社会思潮变化：向“神秘主义 vs 法学”的**神秘主义**方向轻微移动（`societal_value_tiny_move_to_left`）。
  - **教士阶层**满意度**轻度下降**（`estate_satisfaction_mild_penalty`）。

**背景介绍**：
作为信奉基督教并保留了凯尔特传统的国家，宫廷语言并非拉丁语等礼仪语言，这在国内，尤其是与教会的关系上，可能引发关于文化认同、宗教权威与世俗权力之间的张力。国家需要决定如何处理这一独特的文化遗产与普世教会体系之间的潜在冲突。

**完整事件代码**：
```pdx
ireland.20 = {
	type = country_event	
	title = ireland.20.title
	desc = ireland.20.desc
	
	trigger = {
		religion.group = religion_group:christian
		NOT = { court_language = liturgical_language }

		has_reform = government_reform:celtic_traditions_reform
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = ireland.20.a
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
		remove_reform = government_reform:celtic_traditions_reform
	}

	option = {
		name = ireland.20.b
		add_gold = 					{ value = root.monthly_income_trade_and_tax multiply = -6 }
		add_gold_to_estate = {
			estate_type = estate_type:clergy_estate
			value = {
				value = root.monthly_income_trade_and_tax 
				multiply = 6
			}
		}

	}

	option = {
		name = ireland.20.c
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }
		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_mild_penalty
		}
	}
}
```