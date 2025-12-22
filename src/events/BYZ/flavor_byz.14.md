## flavor_byz.14 拜占庭贵族提议赞助海军

**时间范围**：1338.1.1 - 1360.1.1（每月 1% 概率）

**触发条件**：
- 国家未处于战争状态（`at_war = no`）
- 国家至少拥有一个沿海省份（`any_owned_location = { is_coastal = yes }`）
- 国家未拥有贵族特权“贵族赞助海军”（`NOT = { has_estate_privilege = estate_privilege:noble_sponsored_navy }`）

**关键效果**：
- **选项 A (flavor_byz.14.a)**：
  - 从国库扣除相当于4个月总收入与贸易收入总和的黄金，给予贵族阶层。
  - 若未拥有特权“贵族赞助海军”，则授予此特权。
  - 根据贵族阶层的影响力（`magnate_power`），在人口最多的沿海省份创建相应数量的桨帆船（`sub_unit_category:navy_galley`）。
  - 增加相当于6个月的水手收入。
  - 政府权力受到严重惩罚（`add_government_power = government_power_severe_penalty`）。
- **选项 B (flavor_byz.14.b) [历史选项]**：
  - 显示自定义提示“贵族将不再提供此提议”。
  - 政府权力获得小幅增益（`add_government_power = government_power_mild_bonus`）。
  - 贵族阶层满意度受到严重惩罚（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }`）。

**背景介绍**：
14世纪中叶，拜占庭帝国在经历了一系列内忧外患后，国力大不如前。帝国海军曾是地中海东部的重要力量，但此时已严重衰落。一些拥有财富和沿海地产的贵族阶层看到了重建海军对保护自身贸易利益和领土安全的重要性，因此向皇帝提议，由他们出资赞助，在帝国的主要沿海城市建造一批新的桨帆船，以增强帝国的海上防御和威慑能力。然而，接受贵族的大笔资助也意味着皇帝需要让渡部分政治权力或给予他们相应的特权，这可能会加强贵族阶层对中央朝廷的影响力。

**完整事件代码**：
```pdx
flavor_byz.14 = { #
	type = country_event
	title = flavor_byz.14.title
	desc = flavor_byz.14.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BYZ
		from = 1338.1.1
		to = 1360.1.1
		monthly_chance = 1
	}

	trigger = {
		at_war = no
		any_owned_location = { is_coastal = yes }
		NOT = { has_estate_privilege = estate_privilege:noble_sponsored_navy }
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }
		set_variable = {
			name = magnate_power
			value = "estate_power(estate_type:nobles_estate)"
		}
		change_variable = {
			name = magnate_power
			multiply = 10
			add = 2
		}
		ordered_owned_location = {
			limit = { is_coastal = yes }
			order_by = population
			max = 1
			check_range_bounds = no
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_byz.14.a

		add_gold_to_estate = {
			estate_type = estate_type:nobles_estate
			value = {
				value = monthly_income_trade_and_tax
				multiply = -4
			}
		}
		if = {
			limit = {
				NOT = { has_estate_privilege = estate_privilege:noble_sponsored_navy }
			}
			grant_estate_privilege = estate_privilege:noble_sponsored_navy
		}
		while = {
			limit = { var:magnate_power > 1 }
			scope:target_location = { create_sub_unit_of_category = sub_unit_category:navy_galley }
			change_variable = {
				name = magnate_power
				subtract = 1
			}
		}
		add_sailors = { value = monthly_sailors multiply = 6 }
		add_government_power = government_power_severe_penalty
	}

	option = {
		name = flavor_byz.14.b
		historical_option = yes

		custom_tooltip = byz_magnates_wont_offer_again_tt
		add_government_power = government_power_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
	}

	after = {
		if = {
			limit = { has_variable = magnate_power }
			remove_variable = magnate_power
		}
	}
}
```