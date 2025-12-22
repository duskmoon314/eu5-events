## flavor_tur.168 希腊人的不满

**时间范围**：1737.1.1 - 1837.1.1，每月 5% 概率触发

**触发条件**：
- 国家为 `TUR`（奥斯曼帝国）。
- 已拥有 `millets`（米利特制度）这一进步。
- 不满足以下两个条件**同时**成立：
  - 社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权） ≥ 50。
  - 社会价值观 `serfdom_vs_free_subjects`（农奴制 vs 自由民） ≥ 50。
- 国家主流文化**不是** `greek_culture`（希腊文化）。
- 国家总人口中，`greek_culture`（希腊文化）人口占比大于 0%。
- 至少拥有一个满足以下条件的省份：
  - 位于 `balkan_region`（巴尔干地区）。
  - 该省份的主流文化为 `greek_culture`（希腊文化）。
  - 该省份存在至少一个文化为 `turkish_culture`（土耳其文化）的人口。

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_tur.168.a`
  - 效果：
    - 所有位于 `balkan_region`（巴尔干地区）且由本国拥有的希腊文化人口，其满意度将遭受 `pop_satisfaction_ultimate_penalty`（终极惩罚）。
    - 获得 `prestige_mild_bonus`（少量威望加成）。
    - 在 20 至 40 天后，必定以静默方式触发事件 `flavor_tur.169`。

- **选项 B**：
  - 名称：`flavor_tur.168.b`
  - 效果：
    - 所有位于 `balkan_region`（巴尔干地区）且由本国拥有的希腊文化人口，其满意度将遭受 `pop_satisfaction_mild_penalty`（轻微惩罚）。
    - 遭受 `prestige_severe_penalty`（严重威望惩罚）。
    - 社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）向“右”（即地方分权方向）发生 `societal_value_large_move_to_right`（大幅移动）。
    - 社会价值观 `serfdom_vs_free_subjects`（农奴制 vs 自由民）向“右”（即自由民方向）发生 `societal_value_large_move_to_right`（大幅移动）。

- **选项 C**：
  - 名称：`flavor_tur.168.c`
  - 效果：
    - 所有位于 `balkan_region`（巴尔干地区）且由本国拥有的希腊文化人口，其满意度将遭受 `pop_satisfaction_ultimate_penalty`（终极惩罚）。
    - 损失 `government_power_mild_penalty`（少量政府力量）。

**背景介绍**：
在18至19世纪，奥斯曼帝国治下的巴尔干地区，尤其是希腊人口聚居地，因宗教、文化差异和帝国中央政府的政策而长期积累不满。随着民族意识的觉醒和外部思潮的影响，希腊人对自治和权利的诉求日益强烈，与帝国统治阶层及当地土耳其定居者之间的矛盾逐渐激化，成为帝国统治不稳定的重要因素。此事件模拟了希腊社区可能爆发的动荡以及奥斯曼帝国统治者面临的几种应对选择。

**完整事件代码**：
```pdx
flavor_tur.168 = { #The Grievances of Greece
	type = country_event
	title = flavor_tur.168.title
	desc = flavor_tur.168.desc

	historical_info = flavor_tur.168.historical_info


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1737.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_advance = millets

		NAND = {
			societal_value:centralization_vs_decentralization >= 50
			societal_value:serfdom_vs_free_subjects >= 50
		}

		NOT = {
			culture = culture:greek_culture
		}

		"culture_percentage_in_country(culture:greek_culture)" > 0
		any_owned_location = {
			region = region:balkan_region
			dominant_culture = culture:greek_culture
			any_pop = {
				culture = culture:turkish_culture
			}
		}
	}

	immediate = {

		random_owned_location = {
			limit = {
				region = region:balkan_region
				dominant_culture = culture:greek_culture
				any_pop = {
					culture = culture:turkish_culture
				}
			}
			save_scope_as = uprising_location
		}

		scope:uprising_location = {
			random_pop = {
				limit = { culture = culture:turkish_culture }
				add_pop_size = {
					value = pop_size
					multiply = -0.5
				}
			}
		}
	}


	option = {
		name = flavor_tur.168.a
		historical_option = yes

		custom_tooltip = {
			text = greek_uprising_aggravated
			every_owned_location = {
				limit = {
					region = region:balkan_region
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:greek_culture
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}

		add_prestige = prestige_mild_bonus

		trigger_event_silently = {
			id = flavor_tur.169
			days = { 20 40 }
		}
	}

	option = {
		name = flavor_tur.168.b


		custom_tooltip = {
			text = greeks_appeased
			every_owned_location = {
				limit = {
					region = region:balkan_region
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:greek_culture
					}
					add_pop_satisfaction = pop_satisfaction_mild_penalty
				}
			}
		}

		add_prestige = prestige_severe_penalty

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_large_move_to_right }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_large_move_to_right }
	}

	option = {
		name = flavor_tur.168.c


		custom_tooltip = {
			text = greek_uprising_milder
			every_owned_location = {
				limit = {
					region = region:balkan_region
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:greek_culture
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}

		add_government_power = government_power_mild_penalty
	}
}
```