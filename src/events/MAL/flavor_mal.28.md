## flavor_mal.28 马里贡赋体系

**时间范围**：1500.4.1 - 1600.1.1（每月 2% 概率）

**触发条件**：
- 国家标签为 `MAL`（马里）。
- 拥有至少 5 个附庸国。
- 所有附庸国的独立倾向均小于或等于 35%。

**关键效果**：
- **选项 A (`flavor_mal.28.a`)**: 采纳政府改革“马里贡赋体系”（`malian_tribute_system`）。
- **选项 B (`flavor_mal.28.b`)**: 不采纳该改革，社会价值“中央集权 vs 地方分权”向左移动（趋向地方分权）。

**背景介绍**：
在16世纪，马里帝国面临着管理其广阔领土和众多附庸国的挑战。为了有效整合资源并维持对附属政权的控制，帝国统治者考虑建立一套系统性的贡赋制度。这一事件反映了马里统治阶层在中央集权与地方传统自治之间寻求平衡的关键决策点，其选择将深刻影响帝国的行政结构与长期稳定。

**完整事件代码**：
```pdx
flavor_mal.28 = {
	type = country_event
	title = flavor_mal.28.title
	desc = flavor_mal.28.desc

	dynamic_historical_event = {
		tag = MAL
		from = 1500.4.1
		to = 1600.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		any_subject = {
			count >= 5
			liberty_desire <= 35
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
		unlock_government_reform_effect = { type = malian_tribute_system }
	}

	option = {
		name = flavor_mal.28.a
		add_reform = government_reform:malian_tribute_system
	}

	option = {
		name = flavor_mal.28.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
	}
}
```