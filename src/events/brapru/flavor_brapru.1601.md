## flavor_brapru.1601 信贷工厂破产

**时间范围**：1610.1.1 - 1640.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有阶层特权：`estate_privilege:bra_kreditwerk`

**关键效果**：
- **选项 A** (历史选项)
  - 设置变量 `bra_kreditwerk_reformed`
  - 撤销阶层特权 `estate_privilege:bra_kreditwerk`
  - 移除变量 `bra_kreditwerk`
  - 授予阶层特权 `estate_privilege:bra_kreditwerk_reformed`
  - 增加市民阶层满意度（轻微惩罚）
  - 降低稳定度（轻微惩罚）

- **选项 B**
  - 撤销阶层特权 `estate_privilege:bra_kreditwerk`
  - 移除变量 `bra_kreditwerk`
  - 降低市民阶层满意度（严重惩罚）
  - 降低稳定度（严重惩罚）

- **选项 C**
  - 减少金币（规模 -6）
  - 增加市民阶层满意度（轻微增益）
  - 增加稳定度（轻微增益）

**背景介绍**：
该事件模拟了勃兰登堡-普鲁士地区历史上著名的“信贷工厂”（Kreditwerk）破产危机。信贷工厂是勃兰登堡选帝侯为管理财政和债务而设立的早期金融机构，在17世纪上半叶因财政压力和管理问题面临破产。这一事件对普鲁士的财政体系、市民阶层（资产阶级）与国家关系产生了深远影响，迫使统治者进行财政改革或承担严重的政治经济后果。

**完整事件代码**：
```pdx
flavor_brapru.1601 = { #Bankruptcy of the Kreditwerk
	type = country_event
	title = flavor_brapru.1601.title
	desc = flavor_brapru.1601.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"
	

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1610.1.1
		to = 1640.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		has_estate_privilege = estate_privilege:bra_kreditwerk
	}

	option = {
		name = flavor_brapru.1601.a
		historical_option = yes
		set_variable = bra_kreditwerk_reformed
		revoke_estate_privilege = estate_privilege:bra_kreditwerk
		remove_variable = bra_kreditwerk
		grant_estate_privilege = estate_privilege:bra_kreditwerk_reformed
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_penalty }
		add_stability = stability_mild_penalty
	}
	option = {
		name = flavor_brapru.1601.b
		revoke_estate_privilege = estate_privilege:bra_kreditwerk
		remove_variable = bra_kreditwerk
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_severe_penalty }
		add_stability = stability_severe_penalty
	}
	option = {
		name = flavor_brapru.1601.c
		change_gold_effect = { scale = -6 }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		add_stability = stability_mild_bonus
	}
}
```