## flavor_kbo.16 阿扎莱盐商

**时间范围**：1375.1.1 - 1450.12.30（每月 1% 概率触发）

**触发条件**：
- 事件仅对标签为 `KBO` 的国家触发。
- 事件在时间范围内仅能触发一次。

**关键效果**：
- **选项 A (盐贸易特权)**：
    - 设置变量 `amenokal_salt_traders_variable`。
    - 授予阶层特权 `amenokal_salt_traders`。
    - 社会价值观 `centralization_vs_decentralization` 向 **右**（去中心化方向）大幅移动。
- **选项 B (强化中央集权)**：
    - 社会价值观 `centralization_vs_decentralization` 向 **左**（中央集权方向）大幅移动。
    - 获得少量稳定性加成 (`stability_mild_bonus`)。
    - 市民阶层 (`burghers_estate`) 满意度遭受极大惩罚 (`estate_satisfaction_extreme_penalty`)。

**背景介绍**：
在14至15世纪，跨撒哈拉的盐贸易是西非萨赫勒地区经济与权力的重要支柱。控制着盐矿和贸易路线的豪萨城邦、桑海帝国等政权，其统治者的财富和影响力很大程度上依赖于对盐商网络的管理。此事件反映了统治者面临的选择：是授予盐商特权以维持繁荣但分散的贸易网络，还是强化中央控制以巩固权力，但可能引发商人阶层的不满。

**完整事件代码**：
```pdx
flavor_kbo.16 = { #Azalai
	hide_portraits = yes
	type = country_event
	title = flavor_kbo.16.title
	desc = flavor_kbo.16.desc 

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KBO
		from = 1375.1.1
		to = 1450.12.30
		monthly_chance = 1
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		capital = { save_scope_as = target_location }
		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = { #Salt Trade Good
		name = flavor_kbo.16.a 
		
		set_variable = {
			name = amenokal_salt_traders_variable
		}
		grant_estate_privilege = estate_privilege:amenokal_salt_traders

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_right
		}
	}

	option = { #Centralization better
		name = flavor_kbo.16.b 

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_left
		}
		add_stability = stability_mild_bonus 
		add_estate_satisfaction = { type = estate_type:burghers_estate
			value = estate_satisfaction_extreme_penalty
		}
	}
}
```