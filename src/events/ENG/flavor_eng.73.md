## [flavor_eng.73] 英格兰统治委员会事件

**时间范围**：1370.1.1 - 1400.1.1（每月 5% 概率）

**触发条件**：
- 国家已采用 `government_reform:ruling_commission_of_england`（英格兰统治委员会）政府改革。
- 与法国（`c:FRA`）没有停战协议，或者没有处于战争状态。
- 在 `region:france_region`（法兰西地区）内，至少有一个省份的所有者是本国或其附属国。
- 国家存在统治者。

**关键效果**：
- **选项 A (flavor_eng.73.a) - 历史选项**
  - 秘密处决3名随机的内阁成员。
  - 获得 `government_power_extreme_penalty`（政府权力极端惩罚）。
  - 法国对本国获得 `opinion_insulted`（被侮辱）观点修正。

- **选项 B (flavor_eng.73.b)**
  - 损失相当于12倍规模的金钱。
  - 获得 `government_power_extreme_penalty`（政府权力极端惩罚）。

- **选项 C (flavor_eng.73.c)**
  - **触发条件**：统治者拥有 `charismatic_negotiator`（魅力谈判家）特质。
  - 移除变量 `commission_established`。
  - 移除政府改革 `government_reform:ruling_commission_of_england`（英格兰统治委员会）。
  - 秘密处决1名随机的内阁成员。
  - 获得 `government_power_extreme_penalty`（政府权力极端惩罚）。
  - 显示自定义提示 `flavor_eng.73.tt`。

**背景介绍**：
该事件模拟了14世纪后期，英格兰在百年战争期间于法国领土上建立统治委员会后所面临的内外压力。委员会的管理引发了国内贵族的不满和法国的敌意，统治者需要决定如何应对这一危机：是强硬镇压、付出代价妥协，还是依靠个人魅力进行改革。

**完整事件代码**：
```plaintext
flavor_eng.73 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.73.title
	desc = flavor_eng.73.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1370.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		has_reform = government_reform:ruling_commission_of_england

		OR = {
			NOT = { has_truce_with = c:FRA }
			NOT = { is_at_war_with = c:FRA }
		}
		region:france_region = {
			any_location_in_region = {
				OR = {
					owner ?= root
					owner ?= { is_subject_of = root }
				}
			}
		}
		exists = ruler
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:london = {
			save_scope_as = target_province
		}

	}

	option = {
		name = flavor_eng.73.a
		historical_option = yes

		hidden_effect = {

			while = {
				count = 3
				random_cabinet_character = {
					kill_character = {
						target = this
						reason = execution
						killer = ruler
					}
				}
			}

		}

		add_government_power = government_power_extreme_penalty

		c:FRA = {
			add_opinion = {
				target = root
				modifier = opinion_insulted
			}
		}

	}

	option = {
		name = flavor_eng.73.b

		change_gold_effect = { scale = -12 }

		add_government_power = government_power_extreme_penalty

	}

	option = {
		name = flavor_eng.73.c
		trigger = {
			ruler = { has_trait = charismatic_negotiator }
		}

		remove_variable = commission_established

		remove_reform = government_reform:ruling_commission_of_england

		hidden_effect = {

		while = {
			count = 1
			random_cabinet_character = {
				kill_character = {
					target = this
					reason = execution
					killer = ruler
				}
			}
		}

		}

		add_government_power = government_power_extreme_penalty

		custom_tooltip = flavor_eng.73.tt
	}

	historical_info = flavor_eng.73.historical_info

}
```