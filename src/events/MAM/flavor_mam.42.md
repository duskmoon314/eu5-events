## flavor_mam.42 征服塞浦路斯

**时间范围**：1337.1.1 - 1836.1.1，每月 1% 概率触发

**触发条件**：
- 国家为马穆鲁克苏丹国（`tag = MAM`）。
- 完全拥有省份定义 `cyprus_province`（即塞浦路斯全境）。
- 塞浦路斯王国（`c:CYP`）不存在。

**关键效果**：
- **选项 A (历史选项)**：
  - 在 `cyprus_province` 的所有地块上，移除马穆鲁克的核心，并为塞浦路斯王国（`c:CYP`）添加核心。
  - 在这些核心地块上创建塞浦路斯王国（`c:CYP`）。
  - 使塞浦路斯王国成为马穆鲁克的附庸国（类型：`subject_type:vassal`）。
  - 将塞浦路斯王国的国教改为天主教（`religion:catholic`）。
  - 将塞浦路斯王国统治者及其家族成员的宗教改为天主教。
  - 将塞浦路斯王国的地图颜色更改为 `map_cyprus`。
  - 将塞浦路斯王国的政体类型更改为君主制（`government_type:monarchy`）。
  - 为塞浦路斯王国所有阶层增加 `estate_satisfaction_ultimate_bonus` 满意度。
  - 将塞浦路斯王国所有地块的控制度提升至 `control_ultimate_bonus`。
  - 将塞浦路斯王国所有省份的整合度提升至核心（`core`）级别。
- **选项 B**：
  - 在 `cyprus_province` 的所有地块上，将控制度提升 `control_mild_bonus`。

**背景介绍**：
此事件模拟了马穆鲁克苏丹国历史上对塞浦路斯岛的征服与控制。在14世纪至19世纪的漫长时期内，马穆鲁克作为地区强权，有机会完全占领塞浦路斯。事件提供了两种处理方式：一是遵循历史路径，建立一个天主教、君主制的塞浦路斯王国作为其附庸，并进行全面的政治与宗教改造；二是选择直接加强对该地区的控制，而不建立独立的附庸政权。这反映了中世纪晚期地中海东部的权力博弈与领土治理模式。

**完整事件代码**：
```pdx
flavor_mam.42 = { #Conquest of Cyprus
	type = country_event
	title = flavor_mam.42.title
	desc = flavor_mam.42.desc

	fire_only_once = yes

	historical_info = flavor_mam.42.historical_info

	dynamic_historical_event = {
		tag = MAM
		from = 1337.1.1
		to = 1836.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		own_entire_province = province_definition:cyprus_province
		NOT = {
			country_exists = c:CYP
		}
	}

	immediate = {
		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mam.42.a
		historical_option = yes
		custom_tooltip = {
			text = flavor_mam.42.a.tt
			province_definition:cyprus_province = {
				every_location_in_province_definition = {
					remove_core = root
					add_core = c:CYP
				}
			}
			create_country_from_cores_in_our_locations = c:CYP
			c:CYP = {
				make_subject_of = { target = root type = subject_type:vassal }
				change_religion = religion:catholic
				change_religion_for_ruler_and_family = { country = c:CYP religion = religion:catholic }
				change_country_color = map_cyprus
				change_government_type = government_type:monarchy
				add_all_estate_satisfaction = { value = estate_satisfaction_ultimate_bonus }
				change_government_type = government_type:monarchy
				every_owned_location = {
					change_control = control_ultimate_bonus
				}
				every_province = {
					limit = { any_location_in_province = { NOT = { integration_level = core } } }
					change_province_integration = core
				}
			}
		}
	}

	option = {
		name = flavor_mam.42.b
		province_definition:cyprus_province = {
			every_location_in_province_definition = {
				change_control = control_mild_bonus
			}
		}
	}
}
```