## flavor_pap.13 梵蒂冈图书馆扩建

**时间范围**：1450.1.1 - 1500.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有罗马地区。
- 罗马地区至少拥有一座图书馆建筑。

**关键效果**：
- **选项 A** (`flavor_pap.13.a`)：在罗马地区，为国家增加1级 `adm_vatican_library` 建筑。
- **选项 B** (`flavor_pap.13.b`)：在罗马地区，为国家增加1级 `dip_vatican_library` 建筑。
- **选项 C** (`flavor_pap.13.c`)：在罗马地区，为国家增加1级 `mil_vatican_library` 建筑。

**背景介绍**：
在文艺复兴时期，教廷作为欧洲文化与学术的中心之一，其图书馆的收藏与建设具有重要地位。本事件模拟了教宗国（PAP）在15世纪中后期，基于罗马已有的图书馆基础，进一步投资扩建梵蒂冈图书馆，并可能根据不同的管理方向，将其建设为侧重于行政、外交或军事档案与研究的中心。

**完整事件代码**：
```eu5
flavor_pap.13 = {
	type = country_event
	fire_only_once = yes
	title = flavor_pap.13.title
	desc = flavor_pap.13.desc

	dynamic_historical_event = {
		tag = PAP
		from = 1450.1.1
		to = 1500.1.1
		monthly_chance = 10
	}
	
	trigger = {
		owns = 	location:rome
		location:rome = {
			has_building_with_at_least_one_level = library
		}
	}
	
	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	
	option = {
		name = flavor_pap.13.a
		location:rome = {
			change_building_level_in_location = {
				building = building_type:adm_vatican_library
				value = 1
				owner = root
			}
		}
	}
	
	option = {
		name = flavor_pap.13.b
		location:rome = {
			change_building_level_in_location = {
				building = building_type:dip_vatican_library
				value = 1
				owner = root
			}
		}
	}
	
	option = {
		name = flavor_pap.13.c
		location:rome = {
			change_building_level_in_location = {
				building = building_type:mil_vatican_library
				value = 1
				owner = root
			}
		}
	}
}
```