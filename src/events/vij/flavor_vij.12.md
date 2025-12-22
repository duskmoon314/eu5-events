## flavor_vij.12 维查耶纳加尔香料贸易繁荣

**时间范围**：1500.1.1 - 1530.1.1，每月 2% 概率触发

**触发条件**：
- 事件所属国家（`root`）必须拥有并控制 `pazhaverkadu` 地区。
- 在 `pazhaverkadu` 地区内，必须至少存在以下建筑之一：
  - `building_type:market_warehouse`（市场仓库）
  - `building_type:marketplace`（市场）

**关键效果**：
- **选项 A** (`flavor_vij.12.a`)：
  - 在 `pazhaverkadu` 地区应用 `development_mild_bonus` 发展度修正。

**背景介绍**：
该事件模拟了16世纪早期维查耶纳加尔帝国（VIJ）在其重要贸易中心 `pazhaverkadu` 的香料贸易繁荣景象。作为南印度的主要政权，维查耶纳加尔控制着利润丰厚的印度洋贸易网络，其市场与仓库的建设为地区带来了显著的经济增长与发展。

**完整事件代码**：
```plaintext
flavor_vij.12 = {
	type = country_event
	title = flavor_vij.12.title
	desc = flavor_vij.12.desc
	historical_info = flavor_vij.12.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VIJ
		from = 1500.1.1
		to = 1530.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:burghers background = pop_type:burghers }
	}

	trigger = {
		location:pazhaverkadu = {
			owner = root
			controller = root
			any_buildings_in_location = {
				OR = {
					building_type = building_type:market_warehouse
					building_type = building_type:marketplace
				}
			}
		}
	}

	option = {
		name = flavor_vij.12.a
		location:pazhaverkadu = {
			change_development = development_mild_bonus
		}
	}
}
```