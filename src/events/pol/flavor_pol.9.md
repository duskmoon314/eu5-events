## [flavor_pol.9] 涅沙瓦特权授予

**时间范围**：1460.1.1 - 1485.1.1（每月 10% 概率）

**触发条件**：
- 国家未拥有特权：`estate_privilege:nieszawa_privileges`（涅沙瓦特权）。
- 贵族阶层（`estate_type:nobles_estate`）的权力大于王室领地阶层（`estate_type:crown_estate`）的权力。
- 国家拥有统治者。

**关键效果**：
- **选项 A**（历史选项）：
  - 授予特权：`estate_privilege:nieszawa_privileges`（涅沙瓦特权）。
  - 增加大量稳定度（`stability_extreme_bonus`）。
  - 小幅提升贵族阶层满意度（`estate_satisfaction_weak_bonus`）。
- **选项 B**：
  - 大幅降低贵族阶层满意度（`estate_satisfaction_extreme_penalty`）。
  - 大幅降低稳定度（`stability_extreme_penalty`）。

**背景介绍**：
该事件模拟了波兰王国（或波兰立陶宛联邦）在15世纪中后期面临的政治抉择。当时，贵族阶层（什拉赫塔）势力日益强大，时常与王室权力发生冲突。为了维持统治稳定或换取贵族支持，国王有时需要向贵族做出重大让步，授予其新的特权，这深刻影响了波兰未来的政治体制走向。

**完整事件代码**：
```plaintext
flavor_pol.9 = {
	type = country_event
	title = flavor_pol.9.title
	desc = flavor_pol.9.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1460.1.1
		to = 1485.1.1
		monthly_chance = 10
	}

	trigger = {
		NOT = { has_estate_privilege = estate_privilege:nieszawa_privileges }
		"estate_power(estate_type:crown_estate)" < "estate_power(estate_type:nobles_estate)"
		has_ruler = yes
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_pol.9.a
		historical_option = yes
		grant_estate_privilege = estate_privilege:nieszawa_privileges
		add_stability = stability_extreme_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
	}
	option = {
		name = flavor_pol.9.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }
		add_stability = stability_extreme_penalty
	}
}
```