## flavor_kor.37 朝鲜宗教政策抉择

**时间范围**：1390.1.1 - 1821.1.1（每月 10% 概率触发）

**触发条件**：
- 国家同时是以下两种国际组织的成员：
  1. 拥有政策 `policy:vajrayana_policy` 的国际组织。
  2. 拥有政策 `policy:confucianism_policy` 的国际组织。

**关键效果**：
- **选项 A (AI 选择概率 75%)**：
  - 退出所有拥有政策 `policy:vajrayana_policy` 的国际组织。
  - 对已保存为 `target_international_organization` 的特定国际组织（即拥有 `policy:confucianism_policy` 政策的组织）增加变量 `sect_favor` 的值 5 点。
- **选项 B (AI 选择概率 25%)**：
  - 改变社会价值观：`spiritualist_vs_humanist` 向左移动（即偏向精神主义）。

**背景介绍**：
此事件模拟了朝鲜王朝（KOR）在同时参与信奉藏传佛教（金刚乘）和儒家思想的国际组织时，所面临的内外政策与意识形态冲突。作为以儒家思想为官方意识形态的朝鲜王朝，如何处理与周边佛教文化圈（如蒙古、西藏等地）的政治、宗教关系，是其外交与内部整合的重要课题。事件迫使统治者在强化儒家正统地位与接纳多元宗教影响之间做出选择，反映了朝鲜历史上“崇儒抑佛”政策与地缘宗教现实之间的张力。

**完整事件代码**：
```pdx
flavor_kor.37 = {
	type = country_event
	title = flavor_kor.37.title
	desc = flavor_kor.37.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1390.1.1
		to = 1821.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		any_international_organizations_member_of = {
			international_organization_has_policy = policy:vajrayana_policy
		}
		any_international_organizations_member_of = {
			international_organization_has_policy = policy:confucianism_policy
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }

		random_international_organizations_member_of = {
			limit = {
				international_organization_has_policy = policy:confucianism_policy
			}
			save_scope_as = target_international_organization
		}
	}

	option = {
		name = flavor_kor.37.a

		ai_chance = {
			factor = 0.75
		}

		every_international_organizations_member_of = {
			limit = {
				international_organization_has_policy = policy:vajrayana_policy
			}
			remove_country_from_international_organization = ROOT
		}


		custom_tooltip = {
			text = KOR_increase_favor_of_confucianism
			scope:target_international_organization = {
				change_variable = {
					name = sect_favor
					add = 5
				}
			}
		}
	}

	option = {
		name = flavor_kor.37.b

		ai_chance = {
			factor = 0.25
		}

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_left
		}
	}
}
```