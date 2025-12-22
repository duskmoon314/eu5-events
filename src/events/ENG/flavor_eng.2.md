## flavor_eng.2 放弃法国宣称

**时间范围**：1337.1.1 - 1500.1.1（每月 10% 概率）

**触发条件**：
- 国家主流文化为 `english`。
- 国家 `FRA` 存在，且不是 `root` 的附属国。
- 在 `france_region` 地区内，没有任何一个省份的拥有者或拥有者的最高宗主国是 `root`。

**关键效果**：
- **选项 A (flavor_eng.2.a) [历史选项]**：
  - 获得 `stability_extreme_bonus` 稳定度加成。
  - 移除 `root` 在 `france_region` 地区的所有核心省份。
  - 国家 `FRA` 对 `root` 获得 `eng_no_english_in_france` 好感度修正。
- **选项 B (flavor_eng.2.b)**：
  - 获得 `stability_extreme_penalty` 稳定度惩罚。
  - 国家 `FRA` 对 `root` 获得 `eng_refuse_to_give_up_france` 好感度修正。
- **选项 C (flavor_eng.2.c)**：
  - **触发条件**：当前统治者拥有特质 `silver_tongue`。
  - 获得 `prestige_mild_bonus` 威望加成。
  - 显示自定义提示 `flavor_eng.2.tt1`。

**背景介绍**：
该事件模拟了百年战争（1337-1453年）期间或之后，英格兰王国在法国领土上的宣称权问题。随着战争局势的变化或和平条约的签订，英格兰统治者可能面临是否正式放弃对法国王位和领土的历史宣称的政治抉择。这一决定将深刻影响英法两国的关系以及英格兰国内的政治稳定。

**完整事件代码**：
```pdx
flavor_eng.2 = {
	type = country_event
	fire_only_once = yes
	title = flavor_eng.2.title
	desc = flavor_eng.2.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1337.1.1
		to = 1500.1.1
		monthly_chance = 10
	}


	trigger = {

		culture = culture:english

		c:FRA ?= {
			NOT = { is_subject_of = root }
		}

		NOT = {
			region:france_region = {
				any_location_in_region = {
					OR = {
						owner ?= root
						owner ?= { top_overlord ?= root }
					}

				}
			}
		}

	}

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		capital = {
			save_scope_as = target_location
		}

	}

	option = {
		name = flavor_eng.2.a
		historical_option = yes

		add_stability = stability_extreme_bonus

		every_core_location = {
			limit = {
				region = region:france_region
			}
			remove_core = root
		}

		c:FRA ?= {
			add_opinion = {
				target = root
				modifier = eng_no_english_in_france
			}
		}

	}

	option = {
		name = flavor_eng.2.b

		add_stability = stability_extreme_penalty

		c:FRA ?= {
			add_opinion = {
				target = root
				modifier = eng_refuse_to_give_up_france
			}
		}

	}

	option = {
		name = flavor_eng.2.c
		trigger = {
			ruler ?= {
				has_trait = silver_tongue
			}
		}

		add_prestige = prestige_mild_bonus

		custom_tooltip = flavor_eng.2.tt1

	}

	historical_info = flavor_eng.2.historical_info

}
```