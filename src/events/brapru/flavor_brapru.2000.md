## flavor_brapru.2000 维特尔斯巴赫家族的统治

**时间范围**：1338.1.1 - 1800.1.1（每月 20% 概率触发）

**触发条件**：
*   国家拥有统治者。
*   国家**不**拥有 `bra_wittelsbacher_neglect` 修正。

**关键效果**：
*   **选项 A** (`flavor_brapru.2000.a`)：
    *   贵族阶层满意度轻微提升。
    *   神职人员阶层满意度轻微提升。
    *   市民阶层满意度轻微提升。
*   **选项 B** (`flavor_brapru.2000.b`)：
    *   正统性轻微提升。
    *   社会价值观向“中央集权”方向移动。
*   **选项 C** (`flavor_brapru.2000.c`)：
    *   稳定度轻微提升。
    *   威望轻微提升。
*   **选项 D** (`flavor_brapru.2000.d`)：
    *   研究进度轻微提升。
    *   社会价值观向“创新”方向移动。

**背景介绍**：
此事件涉及神圣罗马帝国内部两个重要的德意志邦国——勃兰登堡（BRA）与普鲁士（PRU），聚焦于其历史上长期统治的维特尔斯巴赫家族。事件模拟了该家族统治时期，国家在内政、外交或继承问题上可能面临的抉择，不同的选项将引导国家走向不同的发展路径，影响各阶层关系、国家稳定或思想潮流。

**完整事件代码**：
```plaintext
flavor_brapru.2000  = {
	type = country_event
	title = flavor_brapru.2000.title
	desc = flavor_brapru.2000.desc

	illustration_tags = {
		10 = armed
		10 = interior
	}
	fire_only_once = yes

	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1338.1.1
		to = 1800.1.1
		monthly_chance = 20
	}

	trigger = {
		has_ruler = yes
		NOT = {
			has_country_modifier = bra_wittelsbacher_neglect
		}
	}

	immediate = {
		#event_illustration_estate_background_effect = { background = estate_type:crown_estate }
		#country_room = BRA #country_room = PRU 
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_ruler
		}
		ruler.dynasty = { save_scope_as = root_dynasty }
	}

	option = {
		name = flavor_brapru.2000.a
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}
		add_estate_satisfaction = {
			type = estate_type:burghers_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_brapru.2000.b
		add_legitimacy = legitimacy_mild_bonus
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
	}

	option = {
		name = flavor_brapru.2000.c
		add_stability = stability_mild_bonus
		add_prestige = prestige_mild_bonus
	}

	option = {
		name = flavor_brapru.2000.d
		add_research_progress = research_progress_mild_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_right }
	}
}
```