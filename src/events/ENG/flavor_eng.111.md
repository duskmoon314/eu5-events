## flavor_eng.111 锡矿法危机

**时间范围**：1490.1.1 - 1550.1.1，每月 5% 概率触发

**触发条件**：
- 国家满足以下任一债务条件：
  - 拥有至少5笔贷款。
  - 处于战争状态且拥有至少1笔贷款。
- 国家完全控制并拥有德文郡（`devon_province`）和康沃尔郡（`cornwall_province`）的所有地块。
- 国家拥有变量 `stannary_law`。

**关键效果**：
- **选项 A (历史选项)**：
  - 对德文郡和康沃尔郡所有自有地块造成“微弱惩罚”级别的繁荣度下降。
  - 对德文郡和康沃尔郡所有自有地块中，属于国家且为“农民”或“市民”阶层的人口施加“终极惩罚”级别的不满度。
  - 获得相当于12倍规模的金币。
  - 设置变量 `cornish_rebellion` 为1。
- **选项 B**：
  - 触发条件：统治者外交能力（`dip`）≥ 75。
  - 对德文郡和康沃尔郡所有自有地块添加持续12个月的“锡矿开采减少”修正，以及持续60个月的“特权被撤销”修正。
  - 获得“温和奖励”级别的威望。
- **选项 C**：
  - 对德文郡和康沃尔郡所有自有地块中，属于国家且为“农民”阶层的人口施加“极端奖励”级别的不满度。

**背景介绍**：
该事件模拟了英格兰（及其后继者大不列颠）在1490年至1550年间可能面临的锡矿法危机。锡矿法是中世纪授予康沃尔和德文锡矿区的特殊法律和特权体系，管理着锡的开采和贸易。当王室财政紧张，尤其是战争负债累累时，可能会试图侵犯或修改这些古老特权以增加收入，从而引发矿区民众（特别是依赖采矿权的农民和市民）的强烈不满，甚至可能导致叛乱。事件提供了几种处理方式：强行征税并承受民众怒火（历史选项）、通过外交手段逐步削减特权、或安抚民众以维持稳定。

**完整事件代码**：
```pdx
flavor_eng.111 = {
	hide_portraits = yes
	type = country_event

	fire_only_once = yes

	title = flavor_eng.111.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					AND = {
						at_war = yes
						num_loans >= 5
					}
				}
				desc = flavor_eng.111.desc
			}
			triggered_desc = {
				trigger = { always = yes }
				desc = flavor_eng.111.desc_indebted
			}
		}
	}

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1490.1.1
		to = 1550.1.1
		monthly_chance = 5
	}
	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_coal.dds"
	trigger = {

		OR = {
			num_loans >= 5
			AND = {
				at_war = yes
				num_loans >= 1
			}
		}

		NOT = {
			province_definition:devon_province = {
				any_location_in_province_definition = {
				controller != root
				owner != root
				}
			}
		}

		NOT = {
			province_definition:cornwall_province = {
				any_location_in_province_definition = {
				controller != root
				owner != root
				}
			}
		}

		has_variable = stannary_law

	}
	illustration_tags = {
		10 = regular
		10 = exterior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		province_definition:devon_province = {
			save_scope_as = devon
		}

		province_definition:cornwall_province = {
			save_scope_as = cornwall
		}

		ruler = { save_scope_as = target_character }

	}

	option = {
		historical_option = yes
		name = flavor_eng.111.a

		custom_tooltip = {
			text = flavor_eng.111.a.custom1
			every_owned_location = {
				limit = {
					OR = {
						province_definition = province_definition:cornwall_province
						province_definition = province_definition:devon_province
					}
				}
				change_prosperity = prosperity_weak_penalty
				every_pop = {
					limit = {
						owner = root
						OR = {
							pop_type = pop_type:peasants
							pop_type = pop_type:burghers
						}

					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}

		custom_tooltip = {
			text = flavor_eng.111.a.custom2
		}

		change_gold_effect = { scale = 12 }

		set_variable = { name = cornish_rebellion value = 1 }

		custom_tooltip = flavor_eng.111.tt1

	}

	option = {
		name = flavor_eng.111.b
		trigger = { ruler = { dip >= 75 } }

		custom_tooltip = {
			text = flavor_eng.111.b.custom
			every_owned_location = {
				limit = {
					OR = {
						province_definition = province_definition:cornwall_province
						province_definition = province_definition:devon_province
					}
				}
				add_location_modifier = { modifier = tin_mining_reduced months = 12 mode = add_and_extend }
				add_location_modifier = { modifier = privileges_revoked months = 60 mode = add_and_extend }
			}
		}

		add_prestige = prestige_mild_bonus

		custom_tooltip = flavor_eng.111.tt2

	}

	option = {
		name = flavor_eng.111.c

		every_owned_location = {
			limit = {
				OR = {
					province_definition = province_definition:cornwall_province
					province_definition = province_definition:devon_province
				}
			}
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:peasants
				}
				add_pop_satisfaction = pop_satisfaction_extreme_bonus
			}
		}

	}

	historical_info = flavor_eng.111.historical_info

}
```