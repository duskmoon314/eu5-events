## flavor_eng.140 沃尔特·雷利登场

**时间范围**：1580.1.1 - 1620.1.1（每月 5% 概率）

**触发条件**：
- 国家为英格兰（ENG）或大不列颠（GBR）。
- 已发现东海岸地区（`region:east_coast_region`）的至少一个沿海省份。
- 拥有“允许探索”（`modifier:may_explore`）的修正。
- 拥有巴恩斯特珀尔（`location:barnstaple`）省份。
- 当前没有摄政王（`has_regent = no`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 为角色“沃尔特·雷利”（`character:eng_walter_raleigh`）添加特质“好奇的冒险家”（`trait:curious_adventurer`）。
  - 首都市场添加持续60个月的临时需求“雷利的礼物”（`demand:eng_raleighs_gifts`）。
  - 显示自定义提示 `flavor_eng.140.tt1` 和 `flavor_eng.140.tt2`。
- **选项 B**：
  - **触发前提**：在爱尔兰地区（`region:ireland_region`）拥有或附庸国拥有至少一个省份。
  - 为角色“沃尔特·雷利”添加特质“目标明确”（`trait:goal_oriented`）。
  - 在爱尔兰地区所有由本国或其附庸国拥有的省份上，添加持续5年的修正“雷利的铁腕”（`modifier:raleigh_firm_hand`）。
  - 首都市场添加持续60个月的临时需求“雷利的礼物”。
  - 显示自定义提示 `flavor_eng.140.tt3` 和 `flavor_eng.140.tt4`。
- **选项 C**：
  - 当前统治者行政（`adm`）与外交（`dip`）能力各增加10点。
  - 为角色“沃尔特·雷利”添加特质“不适合陆军指挥”（`trait:unsuited_for_army_command`）和“不适合海军指挥”（`trait:unsuited_for_naval_command`）。
  - 首都市场添加持续60个月的临时需求“雷利的礼物”。
  - 显示自定义提示 `flavor_eng.140.tt5` 和 `flavor_eng.140.tt6`。
- **选项 D**：
  - 秘密处决角色“沃尔特·雷利”（`kill_character_silently`）。
  - 获得少量威望（`add_prestige = prestige_mild_bonus`）。
  - 显示自定义提示 `flavor_eng.140.tt7`。

**背景介绍**：
该事件模拟了伊丽莎白时代著名的探险家、军人、作家沃尔特·雷利爵士的登场。雷利以其在美洲的殖民尝试（如罗阿诺克殖民地）、引入烟草和马铃薯到英国，以及在爱尔兰的军事活动而闻名。事件发生在英国开始积极进行海外探索和殖民扩张的时期，雷利的出现为玩家提供了多种利用这位复杂历史人物的方式，无论是支持其冒险事业、委以管理重任，还是限制其影响力。

**完整事件代码**：
```pdx
flavor_eng.140 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.140.title
	desc = flavor_eng.140.desc

	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1580.1.1
		to = 1620.1.1
		monthly_chance = 5
	}

	trigger = {

		region:east_coast_region = {
			any_location_in_region = {
				is_coastal = yes
				is_discovered_by = root
			}
		}

		modifier:may_explore = yes

		location:barnstaple = { owner = root }

		has_regent = no

	}
	
	illustration_tags = {
		10 = regular
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
		location:barnstaple = { save_scope_as = target_location }

		create_character = {
			first_name = name_walter
			last_name = Raleigh
			adm = 78
			dip = 25
			mil = 90
			birth_date = 1552.1.1
			birth_location = location:barnstaple
			estate = estate_type:burghers_estate
			religion = root.religion
			save_scope_as = walter_raleigh
			script = eng_walter_raleigh
		}

		root = { save_scope_as = target_root_country }

	}

	option = {
		name = flavor_eng.140.a
		historical_option = yes

		character:eng_walter_raleigh ?= {
			add_trait = trait:curious_adventurer
	    }

		capital.market = {
			add_temporary_demand = {
				type = demand:eng_raleighs_gifts
				months = 60
			}
		}

		custom_tooltip = flavor_eng.140.tt1
		custom_tooltip = flavor_eng.140.tt2

	}

	option = {
		name = flavor_eng.140.b
		trigger = {
			region:ireland_region = {
				any_location_in_region = {
					OR = {
						owner ?= root
						owner ?= { is_subject_of = root }
					}
				}
			}
		}

		character:eng_walter_raleigh ?= {
			add_trait = trait:goal_oriented
	    }

		custom_tooltip = {
			text = flavor_eng.140.custom
			region:ireland_region = {
				every_location_in_region = {
					limit = {
						OR = {
							owner ?= root
							owner = { is_subject_of = root }
						}
					}
					add_location_modifier = {
						modifier = raleigh_firm_hand
						years = 5
						mode = add_and_extend
					}
				}
			}
		}

		capital.market = {
			add_temporary_demand = {
				type = demand:eng_raleighs_gifts
				months = 60
			}
		}

		custom_tooltip = flavor_eng.140.tt3
		custom_tooltip = flavor_eng.140.tt4

	}

	option = {
		name = flavor_eng.140.c

		ruler = {
			add_adm = 10
			add_dip = 10
		}

		character:eng_walter_raleigh ?= {
			add_trait = trait:unsuited_for_army_command
			add_trait = trait:unsuited_for_naval_command
	    }

		capital.market = {
			add_temporary_demand = {
				type = demand:eng_raleighs_gifts
				months = 60
			}
		}

		custom_tooltip = flavor_eng.140.tt5
		custom_tooltip = flavor_eng.140.tt6

	}

	option = {
		name = flavor_eng.140.d

		hidden_effect = { kill_character_silently = scope:walter_raleigh }

		add_prestige = prestige_mild_bonus

		custom_tooltip = flavor_eng.140.tt7

	}

	historical_info = flavor_eng.140.historical_info

}
```