## [flavor_eng.22] 贸易垄断与战争困境

### 时间范围
**1500.1.1 - 1650.1.1**，每月 5% 概率触发。

### 触发条件
事件仅对 **英格兰 (ENG)** 或 **大不列颠 (GBR)** 触发一次。国家必须满足以下所有条件：
*   拥有议会 (`has_parliament = yes`)。
*   授予了市民阶层 **贸易垄断** 特权 (`has_estate_privilege = estate_privilege:trade_monopolies`)。
*   满足以下战争条件之一：
    *   **如果卡斯蒂利亚 (CAS) 存在**：正与卡斯蒂利亚处于战争状态 (`is_at_war_with = c:CAS`)，且该战争已持续超过1年 (`war_length_in_years > 1`)，英格兰/大不列颠在此战争中的战争分数小于或等于0 (`war_score_in_war ... value <= 0`)，并且卡斯蒂利亚是战争的进攻方或防守方领袖 (`attacker_leader = c:CAS` 或 `defender_leader = c:CAS`)。
    *   **否则（卡斯蒂利亚不存在）**：西班牙 (SPA) 国家存在 (`country_exists = c:SPA`)，英格兰/大不列颠正参与一场已持续超过1年的战争 (`war_length_in_years > 1`)，在此战争中的战争分数小于或等于0，并且西班牙是战争的进攻方或防守方领袖 (`attacker_leader = c:SPA` 或 `defender_leader = c:SPA`)。

### 关键效果
*   **选项 A (flavor_eng.22.a) - 历史选项**
    *   撤销市民阶层的 **贸易垄断** 特权 (`revoke_estate_privilege = estate_privilege:trade_monopolies`)。
    *   市民阶层满意度大幅下降 (`add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_extreme_penalty }`)。
    *   若当前时代为 **宗教改革时代 (age_4_reformation)** 或更晚，则社会价值观向 **重商主义** 方向移动 (`change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_right }`)。
    *   获得大量政府力量 (`add_government_power = government_power_extreme_bonus`)。
    *   稳定性小幅下降 (`add_stability = stability_mild_penalty`)。

*   **选项 B (flavor_eng.22.b)**
    *   稳定性大幅下降 (`add_stability = stability_extreme_penalty`)。
    *   若当前时代为 **宗教改革时代** 或更晚，则社会价值观向 **自由贸易** 方向移动 (`change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_left }`)。

### 背景介绍
在16至17世纪，英格兰（及后来的大不列颠）与伊比利亚半岛的强国（先是卡斯蒂利亚，后是西班牙）为争夺海上霸权、殖民地和贸易路线展开了长期斗争。当战争陷入僵局或处于不利局面时，国内因授予市民阶层贸易垄断特权而积聚的矛盾可能爆发。议会面临压力，需要在维持战争努力与安抚国内重要的商业利益集团之间做出艰难抉择。此事件反映了战时经济政策与国内政治稳定的紧张关系。

### 完整事件代码
```pdx
flavor_eng.22 = {
	type = country_event
	fire_only_once = yes
	title = flavor_eng.22.title
	desc = flavor_eng.22.desc
	historical_info = flavor_eng.22.historical_info

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1500.1.1
		to = 1650.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		has_parliament = yes
		has_estate_privilege = estate_privilege:trade_monopolies
		trigger_if = {
			limit = { country_exists = c:CAS }
			is_at_war_with = c:CAS
			any_current_war = {
				war_length_in_years > 1
				root = {
					war_score_in_war = {
						war = prev
						value <= 0
					}
				}
				OR = {
					attacker_leader = c:CAS
					defender_leader = c:CAS
				}
			}
		}
		trigger_else = {
			tag_exists = SPA
			country_exists = c:SPA
			any_current_war = {
				war_length_in_years > 1
				root = {
					war_score_in_war = {
						war = prev
						value <= 0
					}
				}
				OR = {
					attacker_leader = c:SPA
					defender_leader = c:SPA
				}
			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler_or_regent = { save_scope_as = target_character }

		if = {
			limit = { country_exists = c:CAS }
			c:CAS = { save_scope_as = target_country }
		}
		else = {
			c:SPA = { save_scope_as = target_country }
		}
	}

	option = {
		name = flavor_eng.22.a
		historical_option = yes

		revoke_estate_privilege = estate_privilege:trade_monopolies
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_extreme_penalty }
		if = {
			limit = {
				current_age_or_later = { age = age_4_reformation }
			}
			change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_right }
		}

		add_government_power = government_power_extreme_bonus
		add_stability = stability_mild_penalty
	}
	option = {
		name = flavor_eng.22.b

		add_stability = stability_extreme_penalty
		if = {
			limit = {
				current_age_or_later = { age = age_4_reformation }
			}
			change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_left }
		}
	}
}
```