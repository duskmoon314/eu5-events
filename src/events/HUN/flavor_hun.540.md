## [flavor_hun.540] 特兰西瓦尼亚德意志人改信新教

**时间范围**：1530.1.1 - 1550.1.1，每月 10% 概率触发

**触发条件**：
- 国家需控制特兰西瓦尼亚地区（`area:transylvania_area`），且该地区内至少有一个省份满足：
  - 省份所有者为触发国（`owner = root`）。
  - 省份文化统一度小于1（`local_cultural_unity < 1`）。
  - 省份内存在特兰西瓦尼亚德意志文化（`culture:german_transylvanian`）的人口。
- 路德宗（`religion:lutheran`）在游戏中已启用（`is_religion_enabled = yes`）。
- 触发国国教为天主教（`religion = religion:catholic`）。

**关键效果**：
- **历史选项**：选项 `flavor_hun.540.a`
  - 效果：特兰西瓦尼亚地区内，所有特兰西瓦尼亚德意志文化（`culture:german_transylvanian`）的人口，将有30%的比例分裂出来并改信路德宗（`religion:lutheran`）。

**背景介绍**：
该事件模拟了16世纪宗教改革时期，特兰西瓦尼亚地区德意志人社群（通常被称为“特兰西瓦尼亚撒克逊人”）逐渐接受路德宗等新教思想的历史进程。作为匈牙利王国的一部分，该地区的德意志社区在宗教、文化和法律上享有一定自治权，使其成为新教思想传播的沃土。事件中创建的人物约翰·洪特鲁斯（John Honterus）是历史上特兰西瓦尼亚宗教改革的关键人物，他推动了路德宗在该地区的传播和教育改革。

**完整事件代码**：
```pdx
flavor_hun.540 = { #Transylvanian Germans Convert to Protestantism
	type = country_event
	fire_only_once = yes
	title = flavor_hun.540.title
	desc = flavor_hun.540.desc

	dynamic_historical_event = {
		tag = HUN
		from = 1530.1.1
		to = 1550.1.1
		monthly_chance = 10
	}

	historical_info = flavor_hun.540.historical_info

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		create_character = {
			first_name = name_john
			last_name = Honterus
			birth_date = 1498
			birth_location = location:fagaras
			adm = 70
			dip = 80
			mil = 10
			culture = culture:german_transylvanian
			save_scope_as = target_character
		}
	}

	trigger = {
		area:transylvania_area = {
			any_location_in_area = {
				owner = root
				local_cultural_unity < 1
				any_pop = {
					culture = culture:german_transylvanian
				}
			}
		}
		religion:lutheran = {
			is_religion_enabled = yes
		}
		religion = religion:catholic
	}

	option = {
		name = flavor_hun.540.a
		custom_tooltip = {
			text = hungary_transylvanian_germans_convert
			area:transylvania_area = {
				every_location_in_area = {
					every_pop = {
						limit = {
							culture = culture:german_transylvanian
						}
						split_pop = {
							fraction = 0.3
							religion = religion:lutheran
						}
					}
				}
			}
		}
	}
}
```