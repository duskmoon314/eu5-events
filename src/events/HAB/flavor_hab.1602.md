## flavor_hab.1602 新教贵族要求奥地利皈依路德宗

**时间范围**：1545.1.1 - 1575.1.1（每月 1% 概率）

**触发条件**：
*   路德宗宗教已启用。
*   国家拥有统治者。
*   国家宗教为天主教。
*   国内至少存在一个信仰路德宗的贵族阶层人口。

**关键效果**：
*   **选项 A (历史选项)**：
    *   贵族阶层满意度获得轻微提升。
    *   （隐藏效果）全国所有天主教人口中，有 5% 改信路德宗。
*   **选项 B**：
    *   贵族阶层满意度遭受严重惩罚。
    *   国家稳定度遭受严重惩罚。
*   **选项 C**：
    *   **前提条件**：脚本角色 `johann_pfauser_script` 存活且未持有“拒绝在内阁任职”的修正。
    *   国家宗教改为路德宗。
    *   统治者及其家族成员改信路德宗。
    *   （隐藏效果）全国所有天主教人口中，有 25% 改信路德宗。

**背景介绍**：
在宗教改革席卷欧洲的浪潮中，神圣罗马帝国境内的奥地利公国也未能幸免。随着路德宗思想的传播，奥地利国内的部分贵族开始接受新教信仰，并对哈布斯堡王朝坚持的天主教传统产生不满。这一事件反映了16世纪中叶，奥地利统治者在维持天主教正统与安抚国内日益壮大的新教贵族势力之间所面临的政治与宗教压力。

**完整事件代码**：
```pdx
flavor_hab.1602 = { #Protestant Nobles demand lutheran confession for Austria
	hide_portraits = yes
	type = country_event
	title = flavor_hab.1602.title
	desc = flavor_hab.1602.desc
	#historical_info = flavor_hab.1602.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1545.1.1
		to = 1575.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }

		ruler = {
			save_scope_as = target_ruler
		}
		character:johann_pfauser_script = {
			save_scope_as = lutheran_court_preacher
		}
	}

	trigger = {
		religion:lutheran = {
			is_religion_enabled = yes
		}
		has_ruler = yes
		religion = religion:catholic
		any_pop = {
			pop_type = pop_type:nobles
			religion = religion:lutheran
		}
	}

	option = {
		name = flavor_hab.1602.a
		historical_option = yes

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		custom_tooltip = flavor_hab.conversion.tt
		hidden_effect = {
			every_owned_location = {
				every_pop = {
					limit = {
						religion = religion:catholic
					}
					split_pop = {
						fraction = 0.05
						religion = religion:lutheran
					}
				}
			}
		}
	}

	option = {
		name = flavor_hab.1602.b

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		add_stability = stability_severe_penalty
	}

	option = {
		name = flavor_hab.1602.c

		trigger = {
			scope:lutheran_court_preacher = {
				is_alive = yes
				NOT = {
					has_character_modifier = refuses_to_serve_in_cabinet
				}
			}
		}

		change_religion = religion:lutheran
		change_religion_for_ruler_and_family = { country = ROOT religion = religion:lutheran }
		custom_tooltip = flavor_hab.conversion.tt
		hidden_effect = {
			every_owned_location = {
				every_pop = {
					limit = {
						religion = religion:catholic
					}
					split_pop = {
						fraction = 0.25
						religion = religion:lutheran
					}
				}
			}
		}
	}
}
```