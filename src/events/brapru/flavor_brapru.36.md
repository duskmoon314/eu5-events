## flavor_brapru.36 柏林夏里特医院

**时间范围**：1710.1.1 - 1836.1.1，每月 1% 概率触发

**触发条件**：
- 控制柏林地区。

**关键效果**：
- **选项 A (历史选项)**：
  - 在柏林地区建造建筑：`building_type:charite_of_berlin`（柏林夏里特医院）。
  - 社会价值观变化：`traditionalist_vs_innovative`（传统主义 vs 创新）向“右”移动（即趋向创新）。
- **选项 B**：
  - 获得声望惩罚：`prestige_mild_penalty`。
  - 社会价值观变化：`traditionalist_vs_innovative`（传统主义 vs 创新）向“左”移动（即趋向传统主义）。

**背景介绍**：
该事件模拟了18世纪至19世纪初，普鲁士王国或勃兰登堡在柏林建立夏里特医院的历史进程。夏里特医院是欧洲历史悠久且重要的医疗机构，其建立代表了当时在医疗与社会福利领域的进步投资。选择资助建设将推动社会向创新价值观发展，而拒绝或忽视此机会则可能被视为保守，并影响国家声望。

**完整事件代码**：
```pdx
flavor_brapru.36 = { #Charité
	type = country_event
	title = flavor_brapru.36.title
	desc = flavor_brapru.36.desc

	fire_only_once = yes

	historical_info = flavor_brapru.36.historical_info

	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1710.1.1
		to = 1836.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:berlin
	}

	option = {
		name = flavor_brapru.36.a
		historical_option = yes
		location:berlin = {
			construct_building = {
				building_type = building_type:charite_of_berlin
			}
		}
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}
	}

	option = {
		name = flavor_brapru.36.b
		add_prestige = prestige_mild_penalty
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
	}
}
```