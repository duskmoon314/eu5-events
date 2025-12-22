## flavor_rus.53 莫斯科孤儿院的建立

### 时间范围
**1760.1.1 - 1820.1.1**，每月有 **1%** 的概率触发。

### 触发条件
满足以下**所有**条件时，事件可能发生：
1.  **人物条件（满足其一即可）**：
    *   人物 `rus_ivan_betskoy` 存活且在政府内阁中。
    *   当前统治者满足以下任一条件：
        *   拥有 `kind_hearted`（仁慈）特质。
        *   拥有 `great`（伟大）人物修正且为女性。
        *   其第一配偶拥有 `great`（伟大）人物修正。
2.  **地区条件**：
    *   国家拥有并控制 `moscow`（莫斯科）地区。

### 关键效果
事件提供三个选项，其核心效果如下：

*   **选项 A (flavor_rus.53.a) - 历史选项**
    *   设置变量 `moscow_orphanage` 为 1。
    *   在莫斯科地区建造建筑 `building_type:moscow_orphanage`（莫斯科孤儿院）。
    *   社会价值观 `capital_economy_vs_traditional_economy`（资本经济 vs 传统经济）向左移动。
    *   大幅增加 `burghers_estate`（市民阶层）的阶层满意度。
    *   AI 选择此选项的概率因子为 1。

*   **选项 B (flavor_rus.53.b)**
    *   设置变量 `moscow_orphanage` 为 1。
    *   在莫斯科地区建造建筑 `building_type:moscow_orphanage`（莫斯科孤儿院）。
    *   社会价值观 `individualism_vs_communalism`（个人主义 vs 集体主义）向右移动。
    *   损失相当于 3 倍规模的金币。
    *   获得少量政府力量。
    *   AI 选择此选项的概率因子为 0.5。

*   **选项 C (flavor_rus.53.c)**
    *   社会价值观 `individualism_vs_communalism`（个人主义 vs 集体主义）向左移动。
    *   大幅增加 `nobles_estate`（贵族阶层）的阶层满意度。
    *   AI 选择此选项的概率因子为 0.5。

### 背景介绍
此事件模拟了18世纪下半叶至19世纪初，俄罗斯帝国在首都莫斯科建立孤儿院的社会改革举措。这一行动通常与开明君主或具有影响力的改革家（如伊万·别茨科伊）的推动有关，旨在通过国家或社会力量救助孤儿，并可能引发关于经济模式、社会价值观以及不同阶层利益的讨论与博弈。

### 完整事件代码
```pdx
flavor_rus.53 = {
	type = country_event
	title = flavor_rus.53.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					character:rus_ivan_betskoy ?= {
						is_alive = yes
						in_cabinet = yes
					}
					ruler ?= {
						NOR = {
							has_trait = kind_hearted
							AND = {
								has_character_modifier = great
								is_female = yes
							}
							first_spouse ?= {
								has_character_modifier = great
							}
						}
					}
				}
				desc = flavor_rus.53.desc_ivan_betskoy_sole_contributor
			}
			triggered_desc = {
				trigger = {
					character:rus_ivan_betskoy ?= {
						is_alive = yes
						in_cabinet = yes
					}
					ruler ?= {
						OR = {
							has_trait = kind_hearted
							AND = {
								has_character_modifier = great
								is_female = yes
							}
							first_spouse ?= {
								has_character_modifier = great
							}
						}
					}
				}
				desc = flavor_rus.53.desc_common_initiative
			}
			triggered_desc = {
				trigger = { always = yes }
				desc = flavor_rus.53.desc_ruler_sole_contributor
			}
		}
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1760.1.1
		to = 1820.1.1
		monthly_chance = 1
	}

	trigger = {

		OR = {
			character:rus_ivan_betskoy ?= {
				is_alive = yes
				in_cabinet = yes
			}
			ruler ?= {
				OR = {
					has_trait = kind_hearted
					AND = {
						has_character_modifier = great
						is_female = yes
					}
					first_spouse ?= {
						has_character_modifier = great
					}
				}
			}
		}

		location:moscow = {
			owner = root
			controller = root
		}
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {

		event_illustration_poptype_effect = { foreground = pop_type:peasants background = pop_type:peasants }

		location:moscow = {
			save_scope_as = target_location
		}

		character:rus_ivan_betskoy ?= {
			save_scope_as = ivan_betskoy
		}

		ruler ?= {
			if = {
				limit = {
					OR = {
						has_trait = kind_hearted
						AND = {
							has_character_modifier = great
							is_female = yes
						}
					}
				}
				save_scope_as = target_character
			}
			first_spouse ?= {
				if = {
					limit = {
						has_character_modifier = great
					}
					save_scope_as = target_character
				}
			}
		}

	}

	option = {
		name = flavor_rus.53.a
		historical_option = yes

		set_variable = {
			name = moscow_orphanage
			value = 1
		}

		location:moscow = {
			construct_building = {
				building_type = building_type:moscow_orphanage
			}
		}

		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_move_to_left
		}


		add_estate_satisfaction = { type = estate_type:burghers_estate
			value = estate_satisfaction_severe_bonus
		}

		custom_tooltip = flavor_rus.53.tt1

		ai_chance = {
			factor = 1
		}

	}

	option = {
		name = flavor_rus.53.b

		set_variable = {
			name = moscow_orphanage
			value = 1
		}

		location:moscow = {
			construct_building = {
				building_type = building_type:moscow_orphanage
			}
		}

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_move_to_right
		}

		change_gold_effect = { scale = -3 }

		add_government_power = government_power_mild_bonus

		custom_tooltip = flavor_rus.53.tt2

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_rus.53.c

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_move_to_left
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_bonus
		}

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_rus.53.historical_info

}
```