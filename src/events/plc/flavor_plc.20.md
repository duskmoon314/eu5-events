## [flavor_plc.20] 贵族特权与改革呼声

### 时间范围
**1600.1.1 - 1700.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家需同时满足以下至少 **4项** 贵族阶层特权：
  - `estate_privilege:golden_liberty`（黄金自由）
  - `estate_privilege:liberum_veto`（自由否决权）
  - `estate_privilege:pacta_conventa`（亨利条款）
  - `estate_privilege:privilege_of_koszyce`（科希策特权）
  - `estate_privilege:nihil_novi`（无新事法案）
  - `estate_privilege:nieszawa_privileges`（涅沙瓦特权）

### 关键效果
**选项 A**
- 为当前主流文化添加 `cultural_influence_severe_bonus`（严重的文化影响力加成）。
- 增加 `stability_mild_bonus`（轻微的稳定度）。

**选项 B**
- 为国家添加名为 `plc_strive_for_reform`（波兰立陶宛联邦的改革努力）的修正，持续 **30年**。
- 自定义提示：`plc_as_long_as_modifier_is_active_revoking_privileges_will_be_easier`（只要此修正生效，废除特权将更容易）。

### 背景介绍
在17世纪，波兰立陶宛联邦的“贵族民主制”达到顶峰，以“黄金自由”为代表的一系列贵族特权（如自由否决权、亨利条款等）极大地限制了王权，并导致中央政府效率低下。当国家同时拥有多项此类特权时，内部关于是否需要改革以加强中央集权、应对外部威胁的争论日益激烈。此事件反映了联邦内部保守派（维护现有特权体系）与改革派（寻求削弱贵族特权、强化国家机器）之间的政治张力。

### 完整事件代码
```plaintext
flavor_plc.20 = {
	type = country_event
	title = flavor_plc.20.title
	desc = flavor_plc.20.desc

	trigger = {
		calc_true_if = {
			has_estate_privilege = estate_privilege:golden_liberty
			has_estate_privilege = estate_privilege:liberum_veto
			has_estate_privilege = estate_privilege:pacta_conventa
			has_estate_privilege = estate_privilege:privilege_of_koszyce
			has_estate_privilege = estate_privilege:nihil_novi
			has_estate_privilege = estate_privilege:nieszawa_privileges
			amount >= 4
		}
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = PLC
		tag = POL
		from = 1600.1.1
		to = 1700.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_plc.20.a

		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
		}

		add_stability = stability_mild_bonus
	}

	option = {
		name = flavor_plc.20.b

		add_country_modifier = {
			mode = add_and_extend
			modifier = plc_strive_for_reform
			years = 30
		}
		custom_tooltip = plc_as_long_as_modifier_is_active_revoking_privileges_will_be_easier
	}
}
```