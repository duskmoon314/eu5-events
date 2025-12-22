## [flavor_bra_dynasty.1005] 假瓦尔德马国王的质疑

**时间范围**：无明确起止日期（事件由条件触发，无固定时间窗口）
**触发概率**：无 `monthly_chance` 字段，为条件满足时触发的即时事件

**触发条件**：
- 国家拥有变量 `bra_fake_waldemar_on_throne`
- 角色 `false_waldemar` 存活（`is_alive = yes`）

**关键效果**：
- **选项 A：调查我们统治者的背景**
  - 效果：静默触发事件 `flavor_bra_dynasty.1006`（将在 2 年后发生）
- **选项 B：这些只是毫无根据的谣言...**
  - 效果：对目标角色（`scope:target_character`）执行以下操作：
    - 移除角色修正 `bra_waldemar_on_the_throne`
    - 添加角色修正 `bra_suspicious_waldemar_on_throne`，持续时间为 -1 年（模式为 `add_and_extend`）

**背景介绍**：
此事件围绕一位自称瓦尔德马（Waldemar）的统治者展开，其身份的真实性受到质疑。当国家已记录存在“假瓦尔德马”变量且该冒名者仍在位时，宫廷或民间开始流传对其出身的怀疑。事件提供了两种应对方式：深入调查其背景以揭开真相，或公开驳斥谣言以稳定统治，但后者可能导致对统治者合法性的持续猜疑。

**完整事件代码**：
```pdx
flavor_bra_dynasty.1005 = {
	type = country_event
	title = flavor_bra_dynasty.1005.title
	illustration_tags = {
		10 = exterior
		10 = regular
	}
	desc = flavor_bra_dynasty.1005.desc

	trigger = {
		has_variable = bra_fake_waldemar_on_throne
		character:false_waldemar = { is_alive = yes }
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	#Research our ruler's backstory
	option = {
		name = flavor_bra_dynasty.1005.a
		custom_tooltip = {
			text = flavor_bra_dynasty.1005.a.tt
			trigger_event_silently = { id = flavor_bra_dynasty.1006 years = 2 }
		}
	}
	#These are just unjustified rumors...
	option = {
		name = flavor_bra_dynasty.1005.b
		scope:target_character = {
			remove_character_modifier = bra_waldemar_on_the_throne
			add_character_modifier = { modifier = bra_suspicious_waldemar_on_throne years = -1 mode = add_and_extend }
		}
	}
}
```