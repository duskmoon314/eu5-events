## [flavor_pol.22] 贵族特权与改革

**时间范围**：1785.1.1 - 1800.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有特权：`liberum_veto`（自由否决权）
- 国家拥有特权：`nieszawa_privileges`（涅沙瓦特权）

**关键效果**：
- **选项 A (flavor_pol.22.a)**：
  - 增加 40 点稳定度
  - 改变社会价值观：重商主义 vs 自由贸易 -3.00

- **选项 B (flavor_pol.22.b)**：
  - 增加 `stability_ultimate_penalty` 点稳定度（稳定度终极惩罚值）
  - 为 `estate_type:nobles_estate`（贵族阶层）增加 `estate_satisfaction_radical_penalty` 点阶层满意度（激进惩罚值）
  - 废除特权：`estate_privilege:liberum_veto`（自由否决权）
  - 废除特权：`estate_privilege:nieszawa_privileges`（涅沙瓦特权）

**背景介绍**：
在18世纪末的波兰立陶宛联邦，以“自由否决权”和“涅沙瓦特权”为代表的贵族特权体系严重削弱了中央政府的权威和行政效率，导致国家在面对内外危机时难以做出有效决策。此事件模拟了国家在改革窗口期面临的抉择：是维持现状以换取短期稳定，还是冒着激怒强大贵族阶层的风险，废除这些阻碍国家现代化的古老特权，以寻求长远发展。

**完整事件代码**：
```plaintext
flavor_pol.22 = {
	type = country_event
	title = flavor_pol.22.title
	desc = flavor_pol.22.desc
	historical_info = flavor_pol.22.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1785.1.1
		to = 1800.1.1
		monthly_chance = 5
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
		name = flavor_pol.22.a
		add_stability = 40
		change_societal_value = { type = mercantilism_vs_free_trade value = -3.00 }
	}
	option = {
		name = flavor_pol.22.b
		add_stability = stability_ultimate_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_radical_penalty }
		revoke_estate_privilege = estate_privilege:liberum_veto
		revoke_estate_privilege = estate_privilege:nieszawa_privileges
	}
}
```