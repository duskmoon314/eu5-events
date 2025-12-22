## flavor_swe.7 瓦隆铁匠移民

**时间范围**：1600.1.1 - 1630.1.1（每月 2% 概率触发）

**触发条件**：
- 本国境内生产铁（`produced_in_country:iron > 0`）。
- 瓦隆尼亚地区（`area:wallonia_area`）内至少有一个地点的主要文化是瓦隆文化（`culture:walloon`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 触发持续120个月的移民潮：
    - 从触发地点（瓦隆尼亚地区人口最多的瓦隆文化地点）向厄斯特约特兰省（`ostergotland_province`）迁移0.1数量的瓦隆文化人口。
    - 从同一触发地点向乌普兰省（`uppland_province`）迁移0.1数量的瓦隆文化人口。
- **选项 B**：
  - 为国家增加大量稳定度（`add_stability = stability_extreme_bonus`）。

**背景介绍**：
该事件模拟了17世纪早期，瑞典在古斯塔夫二世·阿道夫统治时期，为发展本国军事工业，有意识地引进技术工匠的历史。当时瑞典拥有丰富的铁矿资源，但缺乏先进的冶炼和武器制造技术。为此，瑞典从欧洲大陆的工业发达地区，特别是讲瓦隆语的地区（今比利时南部、法国北部），招募熟练的铁匠和冶金工人。这些瓦隆移民将更先进的炼铁、铸炮和武器制造技术带到了瑞典的核心地区（如乌普兰和厄斯特约特兰），极大地提升了瑞典的军事生产能力，为其在三十年战争中的崛起奠定了工业基础。

**完整事件代码**：
```pdx
flavor_swe.7 = {
	type = country_event
	title = flavor_swe.7.title
	desc = flavor_swe.7.desc
	historical_info = flavor_swe.7.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1600.1.1
		to = 1630.1.1
		monthly_chance = 2
	}

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_iron.dds"

	trigger = {
		produced_in_country:iron > 0
		area:wallonia_area = {
			any_location_in_area = {
				dominant_culture = culture:walloon
			}
		}
	}
	immediate = {
		area:wallonia_area = {
			ordered_location_in_area = {
				limit = {
					dominant_culture = culture:walloon
				}
				order_by = population
				max = 1
				save_scope_as = source_location
			}
		}

	}

	option = {
		name = flavor_swe.7.a
		historical_option = yes

		add_migration = {
			owner = this
			from = scope:source_location.province_definition
			to = province_definition:ostergotland_province
			culture = culture:walloon
			amount = 0.1
			months = 120
		}

		add_migration = {
			owner = this
			from = scope:source_location.province_definition
			to = province_definition:uppland_province
			culture = culture:walloon
			amount = 0.1
			months = 120
		}
	}
	option = {
		name = flavor_swe.7.b
		add_stability = stability_extreme_bonus
	}
}
```