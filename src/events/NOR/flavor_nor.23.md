## [flavor_nor.23] 奥斯陆重建

**时间范围**：1610.1.1-1650.1.1，每月 5% 概率触发

**触发条件**：
- 国家拥有至少 3 个港口。
- 国家控制奥斯陆（oslo）地区。

**关键效果**：
- **选项 A (flavor_nor.23.a)**：
  - 国库减少 6 金币。
  - 奥斯陆地区：
    - 繁荣度遭受严重惩罚。
    - 获得持续 15 年的地区修正 `nor_rebuilding_oslo`（模式为叠加并延长）。
- **选项 B (flavor_nor.23.b)**：
  - 奥斯陆地区：
    - 繁荣度遭受严重惩罚。
    - 发展度遭受严重惩罚。

**背景介绍**：
此事件模拟了17世纪早期挪威王国在奥斯陆地区可能面临的一次重大建设或重建挑战。作为斯堪的纳维亚的重要港口城市，奥斯陆的发展与国家的海上实力和财政状况紧密相连。事件迫使统治者在投入巨资进行长期建设与承受地区发展严重倒退之间做出抉择，反映了当时北欧国家在资源有限的情况下管理核心领土的困境。

**完整事件代码**：
```pdx
flavor_nor.23 = {
	type = country_event
	title = flavor_nor.23.title
	desc = flavor_nor.23.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = NOR
		from = 1610.1.1
		to = 1650.1.1
		monthly_chance = 5
	}
	
	trigger = {
		num_of_ports >= 3
		owns = location:oslo
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}
	
	option = {
		name = flavor_nor.23.a
		change_gold_effect = { scale = -6 }

		location:oslo = {
			change_prosperity = prosperity_severe_penalty
			add_location_modifier = { modifier = nor_rebuilding_oslo years = 15 mode = add_and_extend }
		}
	}
	option = {
		name = flavor_nor.23.b
		location:oslo = {
			change_prosperity = prosperity_severe_penalty
			change_development  = development_severe_penalty
		}
	}
}
```