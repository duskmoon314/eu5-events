## flavor_swe.47 瑞典王位继承危机

**时间范围**：1550.1.1 - 1580.1.1（每月 2% 概率）

**触发条件**：
- 政府类型为君主制。
- 当前统治者（国王）为男性，且年龄不小于25岁。
- 当前统治者的父亲至少有一个其他儿子（即统治者的兄弟），该兄弟为男性、成年且在世。

**关键效果**：
- **选项 A (历史选项)**：
  - 将王位传给竞争者（`scope:pretender`，即统治者的兄弟）。
  - 合法性小幅下降（`legitimacy_mild_penalty`）。
  - 贵族阶层满意度大幅提升（`estate_satisfaction_severe_bonus`）。
- **选项 B**：
  - 合法性小幅提升（`legitimacy_mild_bonus`）。
  - 贵族阶层满意度大幅下降（`estate_satisfaction_severe_penalty`）。

**背景介绍**：
此事件模拟了16世纪中后期瑞典可能面临的王位继承危机。在君主制下，当一位年长的国王拥有成年的兄弟时，围绕王位继承的潜在争议便可能浮现。贵族阶层作为王国的重要政治力量，其态度和满意度将直接影响王位的稳固与国家的稳定。事件反映了在血缘、合法性、贵族支持之间进行抉择的典型中世纪继承困境。

**完整事件代码**：
```txt
flavor_swe.47 = {
	hide_portraits = yes
	type = country_event
	title = flavor_swe.47.title
	desc = flavor_swe.47.desc
	historical_info = flavor_swe.47.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1550.1.1
		to = 1580.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		government_type = government_type:monarchy

		ruler ?= {
			is_female = no
			age_in_years >= 25
			father ?= {
				any_child = {
					this != root.ruler
					is_female = no
					is_adult = yes
					is_alive = yes
				}

			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = {
			event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		}

		ruler ?= {
			save_scope_as = ruler_scope_for_ui


			father ?= {
				random_child = {
					limit = {
						this != root.ruler
						is_female = no
						is_adult = yes
						is_alive = yes
					}
					save_scope_as = pretender
				}

			}

		}
	}

	option = {
		name = flavor_swe.47.a
		historical_option = yes
		set_new_ruler = scope:pretender
		add_legitimacy = legitimacy_mild_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
	}

	option = {
		name = flavor_swe.47.b
		add_legitimacy = legitimacy_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
	}

}
```