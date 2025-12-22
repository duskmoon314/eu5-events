## 2217 中国远征队事件

**时间范围**：无特定起止日期（全局事件）
**触发概率**：无特定月度概率（由其他机制触发）

**触发条件**：
*   国家拥有统治者 (`has_ruler = yes`)

**关键效果**：
*   **选项 A (flavor_chi.2217.a)**：
    *   AI选择权重：基础100，乘以 `chinese_expedition_neutral_ai_weight` 变量。
    *   效果：损失大量政府力量 (`add_government_power = government_power_extreme_penalty`)。

*   **选项 B (flavor_chi.2217.b)**：
    *   AI选择权重：基础100，乘以 `chinese_expedition_positive_ai_weight` 变量。
    *   效果：损失大量政府力量 (`add_government_power = government_power_extreme_penalty`)；损失少量威望 (`add_prestige = prestige_mild_penalty`)；向远征队支付相当于2个月贸易与税收收入 (`monthly_income_trade_and_tax * 2`) 的黄金 (`give_gold_to_expedition`)；提升远征队对我国的看法 (`increase_opinion_of_expedition = yes`)。

*   **选项 C (flavor_chi.2217.c)**：
    *   AI选择权重：基础100，乘以 `chinese_expedition_negative_ai_weight` 变量。
    *   效果：降低远征队对我国的看法 (`decrease_opinion_of_expedition = yes`)。

**背景介绍**：
此事件模拟了国家内部（可能由贵族阶层发起）组织的一次特殊远征或使团来访。统治者面临抉择：是忽视或消极应对（选项A），还是以财政支持换取友好关系（选项B），或是直接采取对抗态度（选项C）。事件反映了中央政权在处理内部势力倡议时，在权威、声望、财政和外交关系之间的权衡。

**完整事件代码**：
```pdx
flavor_chi.2217 = {
	type = country_event
	title = flavor_chi.2217.title
	desc = flavor_chi.2217.desc

	trigger = {
		has_ruler = yes
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		set_chinese_expedition_scopes = yes
		if = {
			limit = {
				is_ai = no
			}
			event_illustration_estate_background_effect = { background = estate_type:nobles_estate }
			scope:expedition_initiator = {
				event_illustration_estate_foreground_effect = { foreground = estate_type:nobles_estate }
			}
		}
		set_chinese_expedition_scopes = yes
		set_local_variable = {
			name = tribute_cost
			value = {
				value = monthly_income_trade_and_tax
				multiply = { 1 2 }
			}
		}
	}

	option = {
		name = flavor_chi.2217.a

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_neutral_ai_weight
				}
			}
		}
		
		add_government_power = government_power_extreme_penalty
	}

	option = {
		name = flavor_chi.2217.b

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_positive_ai_weight
				}
			}
		}
		
		add_government_power = government_power_extreme_penalty
		add_prestige = prestige_mild_penalty
		give_gold_to_expedition = {
			value = local_var:tribute_cost
		}
		increase_opinion_of_expedition = yes
	}

	option = {
		name = flavor_chi.2217.c

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_negative_ai_weight
				}
			}
		}
		
		decrease_opinion_of_expedition = yes
	}
	
	after = {
		visitation_event_pulse = yes
	}
}
```