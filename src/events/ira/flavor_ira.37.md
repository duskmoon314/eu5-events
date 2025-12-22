## flavor_ira.37 亚美尼亚社群与统治者的抉择

**时间范围**：1550.1.1 - 1600.1.1 （每月 2% 概率触发）

**触发条件**：
- 国家文化不是亚美尼亚文化。
- 国家人口中亚美尼亚文化人口占比超过 5%。

**关键效果**：

**选项 A：`flavor_ira.37.a`**
- **亚美尼亚文化**获得“文化影响力严重增益”与“文化传统严重增益”。
- **国家主流文化**获得“文化影响力轻微减益”与“文化传统轻微减益”。
- 一位新创建的、能力出众的亚美尼亚东正教人物（30岁，行政/外交/军事能力在40-80之间）将加入你的国家。
- **贵族阶层**获得“阶层满意度轻微减益”。
- 所有属于你的、文化为亚美尼亚的人口获得“人口满意度严重增益”。

**选项 B：`flavor_ira.37.b`**
- **国家主流文化**获得“文化影响力严重增益”与“文化传统严重增益”。
- **贵族阶层**获得“阶层满意度轻微增益”。
- 所有属于你的、文化为亚美尼亚的人口获得“人口满意度轻微减益”。
- **隐藏效果**：当前统治者或摄政王（若存在）将被秘密处决。

**背景介绍**：
在16世纪中后期，随着亚美尼亚社群在非亚美尼亚文化国家中逐渐壮大，其影响力与诉求也随之增长。统治者面临一个关键抉择：是接纳并利用亚美尼亚社群的人才与力量，以换取其忠诚，但这可能引发主流文化群体的不满；还是选择强化主流文化的地位，安抚国内贵族，但这会疏远并压制亚美尼亚社群。这个事件反映了多民族帝国中文化政策与统治稳定性的复杂平衡。

**完整事件代码**：
```plaintext
flavor_ira.37 = {
	type = country_event
	title = flavor_ira.37.title
	desc = flavor_ira.37.desc

	dynamic_historical_event = {
		tag = IRA
		from = 1550.1.1
		to = 1600.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		culture_percentage_in_country = {
			culture = culture:armenian_culture
			value > 0.05
		}

		culture != culture:armenian_culture
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		create_character = {
			culture = culture:armenian_culture
			religion = religion:orthodox
			age = 30
			adm = {
				40
				80
			}
			dip = {
				40
				80
			}
			mil = {
				40
				80
			}
			save_scope_as = target_character2
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_ira.37.a

		culture:armenian_culture = {
			add_cultural_influence = cultural_influence_severe_bonus
			add_cultural_tradition = cultural_tradition_severe_bonus
		}

		culture = {
			add_cultural_influence = cultural_influence_mild_penalty
			add_cultural_tradition = cultural_tradition_mild_penalty
		}

		scope:target_character2 = {
			move_country = root
		}

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_penalty
		}

		custom_tooltip = {
			text = ira_all_armenian_pops_gain_satisfaction
			every_pop = {
				limit = {
					owner ?= root
					culture = culture:armenian_culture
				}
				add_pop_satisfaction = pop_satisfaction_severe_bonus
			}
		}
	}

	option = {
		name = flavor_ira.37.b

		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
			add_cultural_tradition = cultural_tradition_severe_bonus
		}

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}

		custom_tooltip = {
			text = ira_all_armenian_pops_lose_satisfaction
			every_pop = {
				limit = {
					owner ?= root
					culture = culture:armenian_culture
				}
				add_pop_satisfaction = pop_satisfaction_mild_penalty
			}
		}
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```