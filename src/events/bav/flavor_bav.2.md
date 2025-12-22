## flavor_bav.2 继承法改革

**时间范围**：1337.1.1 - 1837.1.1（每月 50% 概率触发）
**触发条件**：
- 国家拥有统治者。
- 国家当前继承法为 `heir_selection:partition_inheritance`（分割继承）。

**关键效果**：
- **选项 A (flavor_bav.2.a)**：
  - **触发条件**：国家拥有 `estate_privilege:right_to_inherit`（继承权）特权。
  - **效果**：
    - 废除 `estate_privilege:right_to_inherit` 特权。
    - 将继承法改为 `heir_selection:cognatic_primogeniture`（男女皆可的长子继承制）。
    - 获得少量威望加成 (`prestige_mild_bonus`)。
    - 承受激进程度的稳定度惩罚 (`stability_radical_penalty`)。
    - 承受激进程度的贵族阶层满意度惩罚 (`estate_satisfaction_radical_penalty`)。
- **选项 B (flavor_bav.2.b)**：
  - **触发条件**：国家**不**拥有 `estate_privilege:right_to_inherit` 特权。
  - **效果**：
    - 将继承法改为 `heir_selection:cognatic_primogeniture`（男女皆可的长子继承制）。
    - 获得少量威望加成 (`prestige_mild_bonus`)。
    - 承受极端程度的稳定度惩罚 (`stability_extreme_penalty`)。
    - 承受极端程度的贵族阶层满意度惩罚 (`estate_satisfaction_extreme_penalty`)。
- **选项 C (flavor_bav.2.c)**：
  - **效果**：
    - 承受少量威望惩罚 (`prestige_mild_penalty`)。
    - 获得少量稳定度加成 (`stability_mild_bonus`)。
    - 获得少量贵族阶层满意度加成 (`estate_satisfaction_mild_bonus`)。

**背景介绍**：
该事件模拟了巴伐利亚（BAV）在1337年至1837年间可能面临的继承法改革挑战。在中世纪至近代早期，继承制度是王国稳定的核心。从传统的分割继承制转向更集中、更可预测的长子继承制，往往伴随着与既得利益集团（尤其是拥有“继承权”特权的贵族）的激烈博弈。统治者需要在加强中央集权、确保王位顺利传承与维持国内贵族支持之间做出艰难抉择。

**完整事件代码**：
```pdx
flavor_bav.2 = {
	type = country_event

	title = flavor_bav.2.title
	desc = flavor_bav.2.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BAV
		from = 1337.1.1
		to = 1837.1.1
		monthly_chance = 50
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		has_ruler = yes
		succession_law = heir_selection:partition_inheritance
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = ruler_scope
		}
	}

	option = {
		name = flavor_bav.2.a
		trigger = {
			has_estate_privilege = estate_privilege:right_to_inherit
		}
		revoke_estate_privilege = estate_privilege:right_to_inherit
		change_heir_selection = heir_selection:cognatic_primogeniture

		add_prestige = prestige_mild_bonus
		add_stability = stability_radical_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_radical_penalty }
	}
	option = {
		name = flavor_bav.2.b
		trigger = {
			not = {has_estate_privilege = estate_privilege:right_to_inherit}
		}
		change_heir_selection = heir_selection:cognatic_primogeniture

		add_prestige = prestige_mild_bonus
		add_stability = stability_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }
	}
	option = {
		name = flavor_bav.2.c
		add_prestige = prestige_mild_penalty
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
	}
}
```