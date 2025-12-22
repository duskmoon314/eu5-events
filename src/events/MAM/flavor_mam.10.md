## flavor_mam.10 麦地那的抉择

**时间范围**：1480.1.1 - 1490.1.1（每月 2% 概率触发）

**触发条件**：
- 国家拥有麦地那（Medina）地区。

**关键效果**：
- **选项 A (flavor_mam.10.a) - 历史选项**
  - 国库减少：扣除 `麦地那地区建筑数量 × 50` 金币。
- **选项 B (flavor_mam.10.b)**
  - 麦地那地区最高等级的建筑将受到破坏。具体破坏等级为 `1 + (麦地那地区建筑总数 ÷ 5)`。

**背景介绍**：
该事件模拟了马穆鲁克苏丹国（MAM）在15世纪末期对圣城麦地那的管理与维护所面临的挑战。作为伊斯兰教第二大圣城，麦地那的宗教建筑和基础设施需要持续的投入与保护。事件反映了统治者可能需要在财政支出（支付维护费用）与承担建筑损毁风险之间做出艰难抉择。

**完整事件代码**：
```plaintext
flavor_mam.10 = {
	type = country_event
	title = flavor_mam.10.title
	desc = flavor_mam.10.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAM
		from = 1480.1.1
		to = 1490.1.1
		monthly_chance = 2
	}

	trigger = {
		owns = location:medina
	}

	immediate = {
		location:medina = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_mam.10.a
		historical_option = yes

		add_gold = {
			value = location:medina.num_buildings
			multiply = -50
		}
	}
	option = {
		name = flavor_mam.10.b

		location:medina = {
			ordered_buildings_in_location = {
				order_by = building_level
				max = {
					value = 1

					add = {
						value = num_buildings
						divide = 5
					}
				}

				location = { major_destroy_building_levels_in_location = yes }
			}
		}
	}
}
```