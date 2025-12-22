## flavor_pap.37 教皇国事件

**时间范围**：1399.1.1 - 1399.12.31（每月 100% 概率）

**触发条件**：
- 国家标签为 `PAP`（教皇国）。
- 拥有 `rome` 地区。
- 拥有统治者。

**关键效果**：
- **选项 A (历史选项)**：
  - 稳定性：轻微惩罚。
  - 虔诚度：轻微增益。
  - 阶层满意度：
    - `clergy_estate`（神职人员阶层）：轻微惩罚。
    - `peasants_estate`（农民阶层）：轻微增益。
- **选项 B**：
  - 稳定性：轻微增益。
  - 虔诚度：轻微惩罚。
  - 阶层满意度：
    - `clergy_estate`（神职人员阶层）：轻微增益。
    - `peasants_estate`（农民阶层）：轻微惩罚。

**背景介绍**：
此事件模拟了1399年教皇国面临的一次内部决策。作为天主教会的精神与世俗领袖，教皇需要在维护教会权威与安抚底层民众之间做出平衡。事件反映了中世纪晚期教廷在治理其核心领地罗马时，常需权衡神职人员特权与农民诉求的复杂局面。

**完整事件代码**：
```plaintext
flavor_pap.37 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_pap.37.title
	desc = flavor_pap.37.desc

	historical_info = flavor_pap.37.historical_info

	dynamic_historical_event = {
		tag = PAP
		from = 1399.1.1
		to = 1399.12.31
		monthly_chance = 100
	}

	trigger = {
		owns = location:rome
		has_ruler = yes
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_pap.37.a
		historical_option = yes
		add_stability = stability_mild_penalty
		add_devotion = devotion_mild_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_bonus }
	}
	option = {
		name = flavor_pap.37.b
		add_stability = stability_mild_bonus
		add_devotion = devotion_mild_penalty
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_penalty }
	}
}
```