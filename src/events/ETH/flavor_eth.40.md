## flavor_eth.40 流动的首都

**时间范围**：1434.1.1 - 1468.1.1，每月 5% 概率触发

**触发条件**：
- 事件仅能触发一次。
- 仅限国家 `ETH` 在指定时间段内触发。

**关键效果**：
- **选项 A (flavor_eth.40.a)**：
  - 改变社会价值观：`centralization_vs_decentralization` 向“左”（即向集权方向）小幅移动。
  - **历史选项**：此选项被标记为历史选项。
- **选项 B (flavor_eth.40.b)**：
  - 改变社会价值观：`centralization_vs_decentralization` 向“右”（即向分权方向）小幅移动。

**背景介绍**：
此事件反映了埃塞俄比亚帝国（ETH）在15世纪中期面临的一个关键治理抉择。传统上，埃塞俄比亚皇帝并非固定在一个首都进行统治，而是率领宫廷在全国各地巡游，这种“流动的首都”模式既是军事与行政的需要，也是维持对广阔领土及各地贵族控制的一种手段。事件触及了帝国统治的核心矛盾：是加强中央集权、建立固定行政中心，还是维持传统的、更具灵活性与地方适应性的分权巡游体系。这一决策将对国家的长期政治结构产生深远影响。

**完整事件代码**：
```pdx
flavor_eth.40 = { #The Itinerant Capital
	type = country_event
	title = flavor_eth.40.title
	desc = flavor_eth.40.desc
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = ETH
		from = 1434.1.1
		to = 1468.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	option = {
		name = flavor_eth.40.a
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_minor_move_to_left	}
		historical_option = yes
	}
	option = {
		name = flavor_eth.40.b
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_minor_move_to_right }
	}
}
```