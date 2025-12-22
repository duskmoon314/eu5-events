## flavor_tur.15 君士坦丁堡海军设施建设

### 时间范围
- **触发窗口**：1437.1.1 - 1537.1.1
- **触发概率**：每月 5% 概率

### 触发条件
- 国家标签为 **TUR**（奥斯曼帝国）
- 拥有 **君士坦丁堡**（Constantinople）地区

### 关键效果

#### 选项 A：`flavor_tur.15.a`（历史选项）
- **历史选项**：是
- **君士坦丁堡地区效果**：
  - 建造 **帝国哈利克造船厂**（Imperial Halic Shipyards）
  - **海军补给公会**（Naval Supplies Guild）等级提升 1 级
  - 若君士坦丁堡已有至少 1 级海军补给公会，则其等级再提升 1 级
  - 若君士坦丁堡没有海军补给公会，则以 50% 的成本（理由：军事廉价赞助）建造一个
- **社会价值观调整**：**陆军 vs 海军**（Land vs Naval）值增加 5

#### 选项 B：`flavor_tur.15.b`
- **社会价值观调整**：**陆军 vs 海军**（Land vs Naval）值增加 2
- **首都市场效果**：添加持续 48 个月的 **桨帆船建造**（Galley Construction）临时需求

#### 选项 C：`flavor_tur.15.c`
- **社会价值观调整**：**陆军 vs 海军**（Land vs Naval）值向“左”（即更偏向陆军）移动

### 背景介绍
该事件反映了奥斯曼帝国在征服君士坦丁堡（1453年）后，面临如何利用这一战略要地巩固其帝国地位的选择。君士坦丁堡（后改名伊斯坦布尔）不仅是一个重要的政治和宗教中心，也是连接黑海与地中海的咽喉。事件的核心在于帝国是否以及如何投资发展其海军基础设施，以控制海上贸易路线、巩固对爱琴海和黑海沿岸的控制，并应对威尼斯等海上强权的挑战。选项代表了不同的战略侧重：是大力投资永久性海军设施，还是通过短期刺激促进造船业，抑或是维持传统的以陆军为核心的战略导向。

### 完整事件代码
```plaintext
flavor_tur.15 = {
	type = country_event
	title = flavor_tur.15.title
	desc = flavor_tur.15.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.15.historical_info

	trigger = {
		tag = TUR
		owns = location:constantinople
	}

	option = {
		name = flavor_tur.15.a
		historical_option = yes
		location:constantinople = {
			construct_building = {
				building_type = building_type:imperial_halic_shipyards
			}
			change_building_level_in_location = {
				building = building_type:naval_supplies_guild
				value = 1
			}
		}

		if = {
			limit = {
				location:constantinople = {
					has_building_with_at_least_one_level = naval_supplies_guild
				}
			}
			location:constantinople = {
				change_building_level_in_location = {
					building = building_type:naval_supplies_guild
					value = 1
				}
			}
		}
		else = {
			location:constantinople = {
				construct_building = {
					building_type = building_type:naval_supplies_guild
					cost_multiplier = 0.5
					cost_multiplier_reason = "military_cheap_sponsorship"
				}
			}
		}
		change_societal_value = { type = land_vs_naval value = 5 }
	}


	option = {
		name = flavor_tur.15.b
		change_societal_value = { type = land_vs_naval value = 2 }

		capital.market = {
			add_temporary_demand = {
				type = demand:galley_construction
				months = 48
			}
		}
	}

	option = {
		name = flavor_tur.15.c
		change_societal_value = { type = land_vs_naval value = societal_value_move_to_left }
	}
}
```