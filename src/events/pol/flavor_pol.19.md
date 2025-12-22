## [flavor_pol.19] 贵族特权与自由否决权

**时间范围**：1680.1.1 - 1695.1.1，每月 20% 概率

**触发条件**：
- 国家拥有阶层特权 `estate_privilege:liberum_veto`（自由否决权）
- 国家拥有阶层特权 `estate_privilege:nieszawa_privileges`（涅沙瓦特权）

**关键效果**：
- **选项 A (历史选项)**：
  - 增加少量稳定度 (`stability_mild_bonus`)
  - 显示自定义提示 `pol_stag_maybe_more`
- **选项 B**：
  - 大幅降低稳定度 (`stability_ultimate_penalty`)
  - 大幅降低贵族阶层满意度 (`estate_satisfaction_radical_penalty`)
  - 废除阶层特权 `estate_privilege:liberum_veto`
  - 废除阶层特权 `estate_privilege:nieszawa_privileges`

**背景介绍**：
该事件反映了17世纪末波兰立陶宛联邦内部的政治斗争。贵族阶层通过“自由否决权”和“涅沙瓦特权”等制度获得了巨大的政治权力，这些特权在保障贵族自由的同时，也严重削弱了中央王权，导致国家决策效率低下，议会（瑟姆）常常因一名议员的反对而陷入瘫痪。这一时期，联邦内部关于是否改革或废除这些削弱性特权的争论日益激烈。

**完整事件代码**：
```plaintext
flavor_pol.19 = {
	type = country_event
	title = flavor_pol.19.title
	desc = flavor_pol.19.desc
	historical_info = flavor_pol.19.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1680.1.1
		to = 1695.1.1
		monthly_chance = 20
	}

	trigger = {
		has_estate_privilege = estate_privilege:liberum_veto
		has_estate_privilege = estate_privilege:nieszawa_privileges
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_pol.19.a
		historical_option = yes
		add_stability = stability_mild_bonus
		custom_tooltip = pol_stag_maybe_more
	}
	option = {
		name = flavor_pol.19.b
		add_stability = stability_ultimate_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_radical_penalty }
		revoke_estate_privilege = estate_privilege:liberum_veto
		revoke_estate_privilege = estate_privilege:nieszawa_privileges
	}
}
```