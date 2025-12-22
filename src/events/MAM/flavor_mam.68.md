## [flavor_mam.68] 马穆鲁克政府内部事务

**时间范围**  
无特定时间范围（无 `from` 和 `to` 字段），事件可随时触发。

**触发条件**  
- 国家已采用政府改革：`mamluk_government`（马穆鲁克政府）。

**关键效果**  
事件提供三个选项，每个选项均对贵族阶层（`estate_type:nobles_estate`）的满意度产生影响：

- **选项 A**（`flavor_mam.68.a`）：
  - 增加少量稳定度惩罚（`add_stability = stability_mild_penalty`）。
  - 增加贵族阶层少量满意度奖励（`estate_satisfaction_mild_bonus`）。

- **选项 B**（`flavor_mam.68.b`）：
  - 增加少量正统性惩罚（`add_legitimacy = legitimacy_mild_penalty`）。
  - 增加贵族阶层少量满意度奖励（`estate_satisfaction_mild_benus`）。

- **选项 C**（`flavor_mam.68.c`）：
  - 增加贵族阶层少量满意度惩罚（`estate_satisfaction_mild_penalty`）。

**背景介绍**  
该事件反映了马穆鲁克苏丹国（Mamluk Sultanate）内部统治阶层——马穆鲁克（军事奴隶出身的精英阶层）与世袭贵族之间的权力平衡问题。作为以军事奴隶制为基础的独特政体，马穆鲁克政府常需在维持中央权威与安抚贵族势力之间做出抉择，任何政策调整都可能影响统治稳定或贵族忠诚度。

**完整事件代码**  
```plaintext
flavor_mam.68 = {
	type = country_event
	title = flavor_mam.68.title
	desc = flavor_mam.68.desc

	trigger = {
		has_reform = government_reform:mamluk_government
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_mam.68.a
		add_stability = stability_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_mam.68.b
		add_legitimacy = legitimacy_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_mam.68.c
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_penalty
		}
	}
}
```