## flavor_mam.41 爱资哈尔经学院

**时间范围**：1360.1.1 - 1800.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有开罗（Cairo）地区。
- 开罗地区已建有 `building_type:university`（大学）。

**关键效果**：
- **选项 A**：
  - 名称：`flavor_mam.41.a`
  - 效果：
    1.  社会价值观 `traditionalist_vs_innovative` 向“右”移动（即向 `innovative` 方向移动）。
    2.  设置变量 `unlocked_al_azhar_madrasa`。
    3.  在开罗地区建造特殊建筑 `building_type:al_azhar_madrasa`（爱资哈尔经学院）。
- **选项 B**：
  - 名称：`flavor_mam.41.b`
  - 效果：
    1.  社会价值观 `traditionalist_vs_innovative` 向“左”移动（即向 `traditionalist` 方向移动）。

**背景介绍**：
爱资哈尔经学院是位于开罗的一座历史悠久的伊斯兰学术机构，始建于法蒂玛王朝时期。作为世界上最古老的大学之一，它在伊斯兰世界的宗教与学术发展中扮演了核心角色。对于统治埃及的马穆鲁克苏丹国而言，支持或改革这所经学院，是平衡传统宗教权威与社会革新思潮的重要决策，影响着国家的文化发展方向。

**完整事件代码**：
```pdx
flavor_mam.41 = { #The Al Azhar Madrasa
	type = country_event
	title = flavor_mam.41.title
	desc = flavor_mam.41.desc

	fire_only_once = yes

	historical_info = flavor_mam.41.historical_info

	dynamic_historical_event = {
		tag = MAM
		from = 1360.1.1
		to = 1800.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:cairo
		location:cairo = {
			has_building = building_type:university
		}
	}

	immediate = {
		location:cairo = {
		save_scope_as = target_location
		}
	}

	option = {
		name = flavor_mam.41.a
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}
		set_variable = unlocked_al_azhar_madrasa
		location:cairo = {
			construct_building = {
				building_type = building_type:al_azhar_madrasa
			}
		}
	}

	option = {
		name = flavor_mam.41.b
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
	}
}
```