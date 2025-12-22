## flavor_hol.2 多德雷赫特会议

### 时间范围
**1640.1.1 - 1660.1.1**（每月 2% 概率触发）

### 触发条件
- 拥有 `location:dordrecht`（多德雷赫特地区）。
- 国家宗教为 `calvinist`（加尔文宗），且该宗教已启用。
- 宗教已解锁 `gomarism`（戈马尔主义）和 `arminianism`（阿明尼乌主义）这两个宗教特性。
- 国家当前拥有宗教特性 `religious_aspect:gomarism` 或 `religious_aspect:arminianism` 中的至少一个。

### 关键效果
**选项 A：`flavor_hol.2.a`**
- **历史选项**：`historical_option = yes`
- 如果当前拥有宗教特性 `religious_aspect:arminianism`，则移除它。
- 设置变量 `blocked_religious_aspect_arminianism = yes`（封锁阿明尼乌主义宗教特性）。
- 设置变量 `unlocked_instituionalized_gomarism = yes`（解锁制度化的戈马尔主义）。
- 如果当前拥有宗教特性 `religious_aspect:gomarism`，则移除它。
- 添加宗教特性 `religious_aspect:instituionalized_gomarism`（制度化的戈马尔主义）。

**选项 B：`flavor_hol.2.b`**
- 如果当前拥有宗教特性 `religious_aspect:gomarism`，则移除它。
- 设置变量 `blocked_religious_aspect_gomarism = yes`（封锁戈马尔主义宗教特性）。
- 设置变量 `unlocked_instituionalized_arminianism = yes`（解锁制度化的阿明尼乌主义）。
- 如果当前拥有宗教特性 `religious_aspect:arminianism`，则移除它。
- 添加宗教特性 `religious_aspect:instituionalized_arminianism`（制度化的阿明尼乌主义）。

**选项 C：`flavor_hol.2.c`**
- 获得 `stability_extreme_bonus`（巨额稳定度加成）。

### 背景介绍
该事件模拟了历史上1618-1619年在多德雷赫特举行的荷兰归正宗教会全国会议。此次会议旨在解决荷兰归正宗教会内部因雅各布斯·阿明尼乌与弗朗西斯库斯·戈马尔的神学争论（即阿明尼乌主义与戈马尔主义之争）而引发的深刻分裂。会议最终谴责了阿明尼乌主义，并通过了《多德雷赫特信条》，确立了严格的加尔文主义正统教义，对荷兰共和国的宗教和政治格局产生了深远影响。

### 事件代码
```pdxscript
flavor_hol.2 = {
	type = country_event
	title = flavor_hol.2.title
	desc = flavor_hol.2.desc
	historical_info = flavor_hol.2.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = HOL
		tag = NED
		from = 1640.1.1
		to = 1660.1.1
		monthly_chance = 2
	}
	trigger = {
		owns = location:dordrecht
		religion:calvinist = {
			is_religion_enabled = yes
			has_unlocked_religious_aspect_trigger = { type = gomarism }
			has_unlocked_religious_aspect_trigger = { type = arminianism }
		}
		OR = {
			has_religious_aspect = religious_aspect:gomarism
			has_religious_aspect = religious_aspect:arminianism
		}
	}
	illustration_tags = {
		10 = angry
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:dordrecht = { save_scope_as = target_location }
		character:jacobus_arminius = { save_scope_as = loc_jacobus_arminius }
		character:franciscus_gomarus = { save_scope_as = loc_franciscus_gomarus }
	}
	option = {
		name = flavor_hol.2.a
		historical_option = yes
		if = {
			limit = { has_religious_aspect = religious_aspect:arminianism }
			remove_religious_aspect = religious_aspect:arminianism
		}
		custom_tooltip = {
			text = flavor_hol.2.a.tt
			set_variable = { name = blocked_religious_aspect_arminianism value = yes }
			set_variable = { name = unlocked_instituionalized_gomarism value = yes }
			if = {
				limit = { has_religious_aspect = religious_aspect:gomarism }
				remove_religious_aspect = religious_aspect:gomarism
			}
			add_religious_aspect = religious_aspect:instituionalized_gomarism
		}
	}
	option = {
		name = flavor_hol.2.b
		if = {
			limit = { has_religious_aspect = religious_aspect:gomarism }
			remove_religious_aspect = religious_aspect:gomarism
		}
		custom_tooltip = {
			text = flavor_hol.2.b.tt
			set_variable = { name = blocked_religious_aspect_gomarism value = yes }
			set_variable = { name = unlocked_instituionalized_arminianism value = yes }
			if = {
				limit = { has_religious_aspect = religious_aspect:arminianism }
				remove_religious_aspect = religious_aspect:arminianism
			}
			add_religious_aspect = religious_aspect:instituionalized_arminianism
		}
	}
	option = {
		name = flavor_hol.2.c
		add_stability = stability_extreme_bonus
	}
}
```