## [flavor_pap.11] 罗马失守与帕塞托·迪·博尔戈通道

**时间范围**  
无特定时间范围（事件由触发条件决定，无 `from` 和 `to` 限制），触发概率取决于条件满足情况，无 `monthly_chance` 设置。

**触发条件**  
- 国家标签为 `PAP`（教皇国）。
- 首都（`is_capital = yes`）位于罗马地区（`location_key = rome`），且罗马地区不被教皇国控制（`NOT = { controller = c:PAP }`）。
- 国家未拥有修正 `pap_passetto_di_borgo_timer`。

**关键效果**  
- **选项 A（`flavor_pap.11.a`）**  
  - 增加少量威望惩罚（`add_prestige = prestige_weak_penalty`）。
  - 增加大量政府权力惩罚（`add_government_power = government_power_extreme_penalty`）。

- **选项 B（`flavor_pap.11.b`）**  
  - 增加大量政府权力奖励（`add_government_power = government_power_extreme_bonus`）。
  - 随机效果（概率列表）：
    - 10% 概率：处决当前统治者（`kill_character = { target = ruler reason = execution }`）。
    - 90% 概率：无效果。

**背景介绍**  
该事件模拟了教皇国在首都罗马被敌军占领时的危机情景。历史上，帕塞托·迪·博尔戈通道是连接梵蒂冈与圣天使城堡的秘密通道，在危急时刻用于教皇的逃生或军事调动。事件反映了教皇国在失去罗马控制权时可能面临的严峻抉择：要么承受威望与权力的损失，要么采取极端手段（如处决责任人）以重振权威，但后者伴随巨大风险。

**完整事件代码**  
```plaintext
flavor_pap.11 = {
	type = country_event
	title = flavor_pap.11.title
	desc = flavor_pap.11.desc

	trigger = {
		tag = PAP
		scope:target = {
			location_key = rome
			NOT = { controller = c:PAP }
			is_capital = yes
		}
		NOT = { has_country_modifier = pap_passetto_di_borgo_timer }
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		hidden_effect = {
			add_country_modifier = { modifier = pap_passetto_di_borgo_timer months = 60 mode = add_and_extend }
			if = {
				limit = { has_ruler = yes }
				ruler ?= { save_scope_as = target_character }
			}
			else = {
				regent ?= { save_scope_as = target_character }
			}
		}
	}

	option = {
		name = flavor_pap.11.a
		add_prestige = prestige_weak_penalty
		add_government_power = government_power_extreme_penalty
	}
	
	option = {
		name = flavor_pap.11.b
		add_government_power = government_power_extreme_bonus
		random_list = {
			10 = {
				kill_character = {
					target = ruler
					reason = execution
				}
			}
			90 = {
			}
		}
	}
}
```