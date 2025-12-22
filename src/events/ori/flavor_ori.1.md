## flavor_ori.1 奥里萨宗教政策抉择

**时间范围**：1450.1.1 - 1560.1.1，每月 2% 概率触发  
**触发条件**：国家拥有卡塔卡（kataka）地区

**触发条件**：
- 拥有卡塔卡（kataka）地区

**关键效果**：
- **选项 A** (`flavor_ori.1.a`)：
  - 社会价值观改变：灵性主义 vs 人文主义（`spiritualist_vs_humanist`）向左移动（`societal_value_move_to_left`）
  - 增加教士阶层（`clergy_estate`）的阶层满意度（`estate_satisfaction_weak_bonus`）
- **选项 B** (`flavor_ori.1.b`)：
  - 社会价值观改变：灵性主义 vs 人文主义（`spiritualist_vs_humanist`）向右移动（`societal_value_move_to_right`）
  - 增加少量稳定度（`stability_mild_bonus`）

**背景介绍**：
在1450年至1560年间，统治奥里萨（ORI）的君主面临着一个关键的国内政策抉择。这一抉择的核心在于如何平衡国家治理中的宗教力量与社会发展方向。事件的发生以控制卡塔卡地区为前提，这暗示该地区可能是奥里萨的政治或宗教中心之一。统治者需要在强化传统宗教阶层的权威与推动更世俗化、稳定的治理模式之间做出选择，这一决定将深远影响国家的社会价值观走向。

**完整事件代码**：
```pdx
flavor_ori.1 = {
	type = country_event
	title = flavor_ori.1.title
	desc = flavor_ori.1.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = ORI
		from = 1450.1.1
		to = 1560.1.1
		monthly_chance = 2
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		owns = location:kataka
	}

	option = {
		name = flavor_ori.1.a
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_move_to_left }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
	}
	option = {
		name = flavor_ori.1.b
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_move_to_right }
		add_stability = stability_mild_bonus
	}
}
```