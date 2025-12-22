## flavor_hun.110 胡尼奥迪王朝的抉择

**时间范围**：1466年1月1日 - 1470年1月1日（每月 10% 概率触发）

**触发条件**：
- 国家必须拥有统治者。
- `hunyadi_dynasty`（胡尼奥迪王朝）必须存在。
- 当前统治者的王朝必须是 `hunyadi_dynasty`。

**关键效果**：
- **选项 A (flavor_hun.110.a)**：
  - 改变社会价值观：`centralization_vs_decentralization`（集权 vs 分权）向左侧（集权方向）移动。
  - **历史选项**：此选项被标记为历史选项 (`historical_option = yes`)。
- **选项 B (flavor_hun.110.b)**：
  - 改变社会价值观：`belligerent_vs_conciliatory`（好战 vs 和解）向右侧（和解方向）移动。

**背景介绍**：
此事件聚焦于15世纪下半叶的匈牙利王国，当时由著名的胡尼奥迪家族统治。马加什一世·匈雅提（Matthias Corvinus）于1458年加冕，他是一位雄心勃勃且能力出众的君主，致力于加强王权、改革行政与军事，并推动文艺复兴。本事件模拟了在其统治巩固时期（1466-1470年），匈牙利宫廷可能面临的关键政治抉择：是进一步强化中央集权以巩固王室权威，还是采取更为和解与安抚的策略来平衡国内各方势力，尤其是强大的贵族阶层。

**完整事件代码**：
```pdx
flavor_hun.110 = {
	type = country_event
	title = flavor_hun.110.title
	desc = flavor_hun.110.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = HUN
		from = 1466.1.1
		to = 1470.1.1
		monthly_chance = 10
	}

	trigger = {
		has_ruler = yes
		dynasty_exists = hunyadi_dynasty
		ruler = { dynasty = dynasty:hunyadi_dynasty }
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_hun.110.a
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_move_to_left	}
		historical_option = yes
	}
	option = {
		name = flavor_hun.110.b
		change_societal_value = { type = belligerent_vs_conciliatory	value = societal_value_move_to_right	}

	}
}
```