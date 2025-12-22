## flavor_ira.49 宗教少数群体的处理

**时间范围**：1500.1.1 - 1580.1.1（每月 1% 概率触发）

**触发条件**：
- 国家主流宗教属于穆斯林宗教组。
- 国家内基督教宗教组人口占比大于5%且小于15%。
- 国家社会价值观中，灵性主义相对于人文主义的倾向值小于-20（即更偏向人文主义）。

**关键效果**：
- **选项 A (flavor_ira.49.a)**：
    - 强制同化：国家内所有基督教人口有概率（35%-20%）将其中的30%-50%人口转换为主流宗教（穆斯林）。
    - 引发不满：所有基督教人口获得“极度不满”的满意度惩罚。
    - 社会价值观转变：社会价值观向“灵性主义”方向移动。
    - 驱逐人物：将事件生成的一名基督教背景的迪米阶层（Dhimmi）人物驱逐。
- **选项 B (flavor_ira.49.b)**：
    - 安抚政策：国家内所有基督教人口获得“极度满意”的满意度奖励。
    - 接纳人物：将事件生成的一名基督教背景的迪米阶层（Dhimmi）人物接纳至本国。

**背景介绍**：
在16世纪的伊斯兰国家，如何处理境内的基督教少数群体是一个重要的内政议题。国家统治者需要在维护宗教正统、社会稳定的灵性主义路线，与展现宽容、促进多元共处的人文主义路线之间做出选择。是采取强制同化政策以强化宗教统一，还是通过宽容政策来换取少数群体的忠诚与满足，不同的决策将对社会结构和国家发展产生深远影响。

**完整事件代码**：
```pdx
flavor_ira.49 = {
	hide_portraits = yes
	type = country_event
	title = flavor_ira.49.title
	desc = flavor_ira.49.desc

	dynamic_historical_event = {
		tag = IRA
		from = 1500.1.1
		to = 1580.1.1
		monthly_chance = 1
	}

	fire_only_once = yes

	trigger = {
		"religion_group_percentage_in_country(religion_group:christian)" > 0.05
		"religion_group_percentage_in_country(religion_group:christian)" < 0.15
		religion.group = religion_group:muslim
		societal_value:spiritualist_vs_humanist < -20
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		random_present_religion_in_country = {
			limit = {
				group = religion_group:christian
			}
			save_scope_as = target_religion
		}

		create_character = {
			estate = estate_type:dhimmi_estate
			mil = {
				40
				80
			}
			adm = {
				40
				80
			}
			dip = {
				40
				80
			}
			religion = scope:target_religion
			age = 30
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_ira.49.a

		custom_tooltip = {
			text = ira_convert_christian_people_tt
			every_pop = {
				limit = {
					owner = root
					religion.group = religion_group:christian
				}
				random_list = {
					35 = {
						split_pop = {
							fraction = 0.3
							religion = root.religion
						}
					}
					30 = {
						split_pop = {
							fraction = 0.4
							religion = root.religion
						}
					}
					25 = {
						split_pop = {
							fraction = 0.45
							religion = root.religion
						}
					}
					20 = {
						split_pop = {
							fraction = 0.5
							religion = root.religion
						}
					}
				}
				add_pop_satisfaction = pop_satisfaction_extreme_penalty
			}
		}

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_left
		}

		scope:target_character = {
			banish_character = yes
		}
	}

	option = {
		name = flavor_ira.49.b

		custom_tooltip = {
			text = ira_happier_christians_tt
			every_pop = {
				limit = {
					owner = root
					religion.group = religion_group:christian
				}
				add_pop_satisfaction = pop_satisfaction_extreme_bonus
			}
		}

		scope:target_character = {
			move_country = root
		}
	}
}
```