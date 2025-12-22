## [flavor_chi.2001] 宝船远航

**时间范围**：无明确起止日期（无 `from` 与 `to` 字段），事件为条件触发型。

**触发条件**：
- 国家需满足 `possibly_impacted_by_treasure_voyages = yes` 条件（即可能受到宝船远航影响）。

**关键效果**：
- **选项 A** (`flavor_chi.2001.a`)：
  - 改变社会价值观：`land_vs_naval`（陆军与海军侧重）向左侧移动（即更偏向陆军）。
  - 禁用宝船远航功能 (`disable_treasure_voyages = yes`)。

**背景介绍**：
该事件模拟了历史上明朝郑和下西洋（宝船远航）结束后，国家战略重心可能发生的转变。面对远航带来的巨大消耗与争议，朝廷内部可能出现主张收缩海上力量、将资源重新集中于陆防与内政的声音。选择停止远航，标志着国家海洋探索政策的重大转折，社会价值观也随之向传统陆权倾斜。

**完整事件代码**：
```pdx
flavor_chi.2001 = {
	type = country_event
	title = flavor_chi.2001.title
	desc = flavor_chi.2001.desc

	major = yes
	major_trigger = {
		possibly_impacted_by_treasure_voyages = yes
	}

	illustration_tags = {
		10 = interior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_chi.2001.a
		
		change_societal_value = {
			type = land_vs_naval
			value = societal_value_move_to_left
		}
		disable_treasure_voyages = yes
	}
}
```