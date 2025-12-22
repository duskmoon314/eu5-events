## [flavor_mor.19] 维齐尔权力的崛起

**时间范围**：1358.1.1 - 1444.1.1，每月 2% 概率触发

**触发条件**：
- 王室地产（`estate_type:crown_estate`）的势力低于 33%
- 贵族阶层（`estate_type:nobles_estate`）的势力高于 40%
- 政府权力低于 75

**关键效果**：
- **历史选项**：选择此选项将：
  - 解锁名为“强大的维齐尔制度”（`powerful_vizierships_reform`）的政府改革。
  - 从内阁中移除所有不属于贵族阶层的成员。
  - 实施“强大的维齐尔制度”政府改革。
  - 附带一个自定义提示，表明“抵抗维齐尔权力会降低废除该制度的要求”。

**背景介绍**：
在14至15世纪的摩洛哥，当王室力量衰弱、贵族势力膨胀且中央政府权力不彰时，国家治理结构可能发生重大转变。此事件模拟了贵族阶层（可能代表柏柏尔部落首领或地方权贵）利用其影响力，推动建立一种由强大维齐尔（高级官员或宰相）主导的行政体系。这种改革旨在通过赋予贵族代理人更多中央权力来稳定国家，但也可能进一步削弱君主的直接控制，为未来的政治斗争埋下伏笔。

**完整事件代码**：
```pdx
flavor_mor.19 = {
	type = country_event
	title = flavor_mor.19.title
	desc = flavor_mor.19.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1358.1.1
		to = 1444.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		"estate_power(estate_type:crown_estate)" < 0.33
		"estate_power(estate_type:nobles_estate)" > 0.4
		government_power < 75
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= { save_scope_as = target_character }
		set_variable = {
			name = viziership_variable
			value = 1
		}
	}

	option = {
		name = flavor_mor.19.a

		hidden_effect = {
			unlock_government_reform_effect = {
				type = powerful_vizierships_reform
			}
		}
		every_cabinet_character = {
			limit = {
				NOT = { has_estate = estate_type:nobles_estate }
			}
			prev = {
				remove_from_cabinet = prev
			}
		}
		add_reform = government_reform:powerful_vizierships_reform

		custom_tooltip = resisting_viziership_lowers_requirements_to_repeal
	}
}
```