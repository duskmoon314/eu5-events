## flavor_eng.185 汉普顿宫会议

**时间范围**：1604.1.1 - 1644.1.1（每月 1% 概率）

**触发条件**：
- 国家主流宗教为 `anglican`（英国国教）。
- 国家人口中，`calvinist`（加尔文宗/清教徒）信仰的人口比例超过 10%。
- 国家拥有并控制 `london`（伦敦）地区。
- 在 `london` 地区存在名为 `hampton_court`（汉普顿宫）的艺术品。

**关键效果**：
- **选项 A (历史选项)**：
  - 在 `great_britain_region`（大不列颠地区）内，所有国家拥有的地区中，所有信仰为 `calvinist` 的人口获得 `pop_satisfaction_ultimate_penalty`（人口满意度终极惩罚）。
  - `clergy_estate`（神职人员阶层）获得 `estate_satisfaction_severe_bonus`（阶层满意度巨额增益）。
  - 显示自定义提示 `flavor_eng.185.tt1` 和 `flavor_eng.185.tt2`。
- **选项 B**：
  - 在 `great_britain_region`（大不列颠地区）内，所有国家拥有的地区中：
    - 所有信仰为 `calvinist` 的人口获得 `pop_satisfaction_extreme_bonus`（人口满意度极大增益）。
    - 所有信仰为 `catholic`（天主教）或 `anglican`（英国国教）的人口获得 `pop_satisfaction_extreme_penalty`（人口满意度极大惩罚）。
  - `clergy_estate`（神职人员阶层）获得 `estate_satisfaction_severe_penalty`（阶层满意度巨额惩罚）。
  - 显示自定义提示 `flavor_eng.185.b.custom1`、`flavor_eng.185.b.custom2` 和 `flavor_eng.185.tt3`。

**背景介绍**：
该事件模拟了1604年在汉普顿宫举行的会议。这次会议由英格兰国王詹姆斯一世召集，旨在回应清教徒（加尔文宗）提出的改革英国国教会的要求。会议最终拒绝了清教徒的大部分提议，重申了国教会的权威和《公祷书》的地位，但也批准了新的《圣经》英译本（即后来的“詹姆斯王译本”）。此事件反映了英格兰宗教改革后，国教会与清教徒之间持续的紧张关系。

**完整事件代码**：
```pdx
flavor_eng.185 = {
	hide_portraits = yes
	type = country_event

	title = flavor_eng.185.title
	desc = flavor_eng.185.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1604.1.1
		to = 1644.1.1
		monthly_chance = 1
	}

	trigger = {

		dominant_religion = religion:anglican

		"religion_percentage_in_country(religion:calvinist)" > 0.1

		location:london = {
			owner = root
			controller = root
			any_work_of_art_in_location = {
				this = work_of_art:hampton_court
			}
		}

	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:london = { save_scope_as = target_location }

		ruler = { save_scope_as = target_character }

	}

	option = {
		historical_option = yes
		name = flavor_eng.185.a

		region:great_britain_region = {
			every_location_in_region = {
				limit = {
					owner ?= root
				}
				every_pop = {
					limit = {
						owner = root
						religion = religion:calvinist
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}

			}
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		custom_tooltip = flavor_eng.185.tt1
		custom_tooltip = flavor_eng.185.tt2

	}

	option = {
		name = flavor_eng.185.b

		custom_tooltip = {
			text = flavor_eng.185.b.custom1
			region:great_britain_region = {
				every_location_in_region = {
					limit = {
						owner ?= root
					}
					every_pop = {
						limit = {
							owner = root
							religion = religion:calvinist
						}
						add_pop_satisfaction = pop_satisfaction_extreme_bonus
					}
					every_pop = {
						limit = {
							owner = root
							OR = {
								religion = religion:catholic
								religion = religion:anglican
							}
						}
						add_pop_satisfaction = pop_satisfaction_extreme_penalty
					}
				}
			}
		}

		custom_tooltip = {
			text = flavor_eng.185.b.custom2
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_penalty
		}

		custom_tooltip = flavor_eng.185.tt3

	}

}
```