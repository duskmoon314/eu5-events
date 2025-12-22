## [flavor_bra_dynasty.1] 维特尔斯巴赫王朝的统治

### 时间范围
**1300.1.1 - 1800.1.1**，每月 **100%** 概率触发。

### 触发条件
- 国家满足条件 `bra_ruled_by_wittelsbacher_trigger = yes`（即由维特尔斯巴赫家族统治）。

### 关键效果
- **历史选项**：`flavor_bra_dynasty.1.a`
  - 正统性 -40
  - 添加国家修正 `bra_wittelsbacher_neglect`，持续 -1 年（模式为叠加并延长）
  - 所有拥有省份的控制度变化（具体效果由本地化文本 `flavor_bra_dynasty.1.a.at` 描述）
  - 其他效果（具体由本地化文本 `flavor_bra_dynasty.1.a.bt` 和 `flavor_bra_dynasty.1.a.ct` 描述）

### 背景介绍
该事件反映了勃兰登堡在维特尔斯巴赫王朝统治时期可能面临的统治危机。作为神圣罗马帝国的重要选侯国，勃兰登堡的稳定对帝国政局具有深远影响。当维特尔斯巴赫家族成员（如路德维希五世）在位时，地方治理可能出现疏忽，导致中央权威下降、地方控制力减弱，进而引发合法性危机和广泛的社会不满。这一事件模拟了王朝统治下可能出现的治理失效及其对领土控制的连锁反应。

### 完整事件代码
```pdx
flavor_bra_dynasty.1 = {
	type = country_event
	title = flavor_bra_dynasty.1.title
	illustration_tags = {
		10 = exterior
		10 = angry
	}
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = { ruler = character:bra_ludwig_v_wittelsbach }
				desc = flavor_bra_dynasty.1.desc
			}
			triggered_desc = {
				desc = flavor_bra_dynasty.1.desc.fallback
			}
		}
	}
		
	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		from = 1300.1.1
		to = 1800.1.1
		monthly_chance = 100
	}
	trigger = {
		bra_ruled_by_wittelsbacher_trigger = yes
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		set_variable = { name = bra_wittelsbacher_investment_var value = -15 }
		bra_set_localization_scopes = yes
	}
	# Brandenburg will prevail!
	option = {
		name = flavor_bra_dynasty.1.a
		historical_option = yes
		add_legitimacy = -40
		add_country_modifier = { modifier = bra_wittelsbacher_neglect years = -1 mode = add_and_extend }
		custom_tooltip = {
			text = flavor_bra_dynasty.1.a.at
			every_owned_location = {
				change_control = control_ultimate_penalty
			}
		}
		custom_tooltip = flavor_bra_dynasty.1.a.bt
		custom_tooltip = flavor_bra_dynasty.1.a.ct
	}
}
```