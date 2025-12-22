## flavor_por.3 香料群岛的传教士

**时间范围**：1480.1.1 - 1700.1.1（每月 5% 概率）

**触发条件**：
- 已发现香料群岛（摩鹿加群岛）的任何地区。
- 国家宗教为天主教。

**关键效果**：
- **选项**：`flavor_por.3.a`
  - 在 `moluccas_area` 地区内，选择最多5个尚未拥有传教建筑 (`missionary_building`) 且主流宗教非天主教的省份（优先选择人口最多的省份）。
  - 在这些省份为事件触发国 (`root`) 建造1级传教建筑。

**背景介绍**：
该事件模拟了葡萄牙帝国在15世纪末至17世纪期间，于其新发现的香料群岛（摩鹿加群岛）进行的传教活动。作为天主教国家，葡萄牙在建立贸易据点的同时，也致力于向当地传播基督教信仰，以巩固其在该地区的文化和宗教影响力。建造传教建筑是这一历史进程在游戏中的具体体现。

**完整事件代码**：
```eu5
flavor_por.3 = { #Missionaries in the Spice Islands
	type = country_event
	title = flavor_por.3.title
	desc = flavor_por.3.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POR
		from = 1480.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {
		discovered_any_in_moluccas_trigger = yes
		religion = religion:catholic
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	
	option = {
		name = flavor_por.3.a
		area:moluccas_area = {
			ordered_location_in_area = {
				limit = {
					NOT = { has_building = building_type:missionary_building }
					NOT = { dominant_religion = religion:catholic }
				}

				order_by = population
				max = 5
				change_building_level_in_location = {
					value = 1
					building = building_type:missionary_building
					owner = root
				}
			}
		}
	}
	historical_info = flavor_por.3.historical_info
}
```