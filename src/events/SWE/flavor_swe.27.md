## flavor_swe.27 斯堪的纳维亚农业改革

**时间范围**：1798.1.1 - 1805.1.1（每月 5% 概率）

**触发条件**：
- 事件仅能触发一次。
- 动态历史事件，仅限国家标签为 `SWE`（瑞典）的国家。
- 必须在1798年1月1日至1805年1月1日之间触发。

**关键效果**：
- **选项 A (flavor_swe.27.a)**：**历史选项**
  - 社会价值观变化：
    - `centralization_vs_decentralization`（中央集权 vs 地方分权）：向“左”（即向中央集权方向）轻微移动。
    - `serfdom_vs_free_subjects`（农奴制 vs 自由民）：向“右”（即向自由民方向）轻微移动。
- **选项 B (flavor_swe.27.b)**：
  - 获得 `stability_mild_bonus`（轻度稳定性加成）。

**背景介绍**：
在18世纪末至19世纪初，瑞典（以及更广泛的斯堪的纳维亚地区）面临着农业和社会结构的变革压力。受启蒙思想影响，以及为了提高农业生产效率和应对人口变化，关于土地所有权、农民地位和中央与地方权力分配的讨论日益激烈。此事件反映了这一时期推动农业现代化和调整社会关系的尝试，可能涉及土地改革、农民权利扩大以及国家治理方式的调整。

**完整事件代码**：
```pdx
flavor_swe.27 = {
	type = country_event
	fire_only_once = yes
	title = flavor_swe.27.title
	desc = flavor_swe.27.desc
	historical_info = flavor_swe.27.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1798.1.1
		to = 1805.1.1
		monthly_chance = 5
	}

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_wheat.dds"

	option = {
		name = flavor_swe.27.a
		historical_option = yes
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }
	}
	option = {
		name = flavor_swe.27.b
		add_stability = stability_mild_bonus
	}
}
```