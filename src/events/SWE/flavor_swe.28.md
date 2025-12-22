## flavor_swe.28 达拉纳农民的不满

### 时间范围
**1740.1.1 - 1750.1.1**，每月有 **5%** 的概率触发。

### 触发条件
- 国家必须完全控制省份 `dalarna_province`（达拉纳）。
- 贵族阶层拥有的特权数量必须多于农民阶层拥有的特权数量。

### 关键效果
**选项 A：`flavor_swe.28.a` (历史选项)**
- 对达拉纳省内所有由玩家控制的农民人口，施加 `pop_satisfaction_extreme_penalty`（人口满意度极端惩罚）。

**选项 B：`flavor_swe.28.b`**
- 改变社会价值观：`centralization_vs_decentralization`（中央集权 vs 地方分权）向“右”移动（即更倾向于地方分权）。

### 背景介绍
此事件反映了18世纪中期瑞典达拉纳地区的社会矛盾。当时，瑞典的贵族阶层享有广泛的特权，而农民阶层则负担沉重，权利受限。当国家完全控制达拉纳省，且贵族特权明显多于农民时，这种不平等极易引发当地农民的强烈不满。事件模拟了统治者面临的选择：是忽视农民诉求（历史选项A，导致农民满意度急剧下降），还是通过调整政策，给予地方更多自主权来缓解矛盾（选项B，推动社会向地方分权倾斜）。

### 完整事件代码
```plaintext
flavor_swe.28 = {
	type = country_event
	title = flavor_swe.28.title
	desc = flavor_swe.28.desc
	historical_info = flavor_swe.28.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1740.1.1
		to = 1750.1.1
		monthly_chance = 5
	}

	trigger = {
		own_entire_province = province_definition:dalarna_province
		num_estate_privileges:nobles_estate > num_estate_privileges:peasants_estate
	}

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}
	
	option = {
		name = flavor_swe.28.a
		historical_option = yes
		every_owned_location = {
			limit = {
				province_definition = province_definition:dalarna_province
			}
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:peasants
				}
				add_pop_satisfaction = pop_satisfaction_extreme_penalty
			}
		}
	}
	option = {
		name = flavor_swe.28.b
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_move_to_right	}
	}
}
```