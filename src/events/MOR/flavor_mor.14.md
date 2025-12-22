## flavor_mor.14 马林王朝的羊毛贸易

### 时间范围
- **事件窗口**：1337.1.1 - 1400.1.1
- **触发概率**：每月 5% 概率

### 触发条件
- 国家处于和平状态（`at_war = no`）

### 关键效果
**选项 A（历史选项）**
- 所有出产羊毛（`goods:wool`）的省份获得持续10年的修正 `banu_marin_wool_modifier`（效果可叠加与延长）。
- 社会价值观 **资本经济 vs 传统经济** 大幅向右移动（`societal_value_huge_move_to_right`）。
- **市民阶层** 满意度遭受严重惩罚（`estate_satisfaction_severe_penalty`）。

**选项 B**
- **部落阶层** 满意度遭受激进惩罚（`estate_satisfaction_radical_penalty`）。
- 社会价值观 **资本经济 vs 传统经济** 向左移动（`societal_value_move_to_left`）。

### 背景介绍
马林王朝（Banu Marin）是13至15世纪统治摩洛哥的柏柏尔人王朝。在14世纪，王朝积极发展经济，特别是利用其控制的北非牧场推动羊毛生产和贸易。此事件反映了王朝试图通过发展羊毛产业来增强国家经济实力，但这可能引发国内传统部落势力与新兴市民商人阶层之间的利益冲突。

### 完整事件代码
```txt
flavor_mor.14 = {	#The Banu Marin
	type = country_event
	title = flavor_mor.14.title
	desc = flavor_mor.14.desc

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_wool.dds"

	historical_info = flavor_mor.14.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		at_war = no
	}


	immediate = {
		ordered_owned_location = {
			order_by = local_control
			limit = {
				raw_material = goods:wool
			}
			max = 1
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_mor.14.a
		historical_option = yes

		custom_tooltip = {
			text = every_location_with_wool_gains_tt
			every_owned_location = {
				limit = { raw_material = goods:wool  }
				add_location_modifier = {
					modifier = banu_marin_wool_modifier
					years = 10
					mode = add_and_extend
				}
			}
		}

		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_huge_move_to_right
		}

		add_estate_satisfaction = {
			type = estate_type:burghers_estate
			value = estate_satisfaction_severe_penalty
		}
	}
	option = {
		name = flavor_mor.14.b

		add_estate_satisfaction = {
			type = estate_type:tribes_estate
			value = estate_satisfaction_radical_penalty
		}
		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_move_to_left
		}
	}
}
```