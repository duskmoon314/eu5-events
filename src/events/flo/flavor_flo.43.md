## flavor_flo.43 沃尔泰拉的明矾矿

### 时间范围
**1450.1.1 - 1499.12.30**（每月 2% 概率触发）

### 触发条件
- 国家拥有 `沃尔泰拉` 地区。
- `维泰博` 地区的原材料为 `明矾`。
- `沃尔泰拉` 地区的原材料为 `明矾`。

### 关键效果
**选项 A：放弃矿山**
- 名称：`flavor_flo.43.a`
- **历史选项**
- 效果：
  - 将 `沃尔泰拉` 地区的原材料更改为 `大理石`。
  - 所有属于本国且类型为 `农民` 的人口，其满意度将受到 `极端惩罚`。
  - 社会价值观 `资本经济 vs 传统经济` 向左移动。

**选项 B：加大开采力度**
- 名称：`flavor_flo.43.b`
- 效果：
  - 国库金钱减少 `12` 单位。
  - 社会价值观 `资本经济 vs 传统经济` 向右移动。

### 背景介绍
在15世纪的意大利，托斯卡纳地区的沃尔泰拉以其丰富的明矾矿藏而闻名。明矾是当时纺织业和皮革制造业中至关重要的媒染剂和鞣制剂，具有极高的经济价值。该事件反映了当地统治者面临的选择：是继续投资开发这一利润丰厚的战略资源，还是出于经济转型或社会稳定的考虑，转而发展其他产业（如开采大理石）。

### 完整事件代码
```txt
flavor_flo.43 = { #The Alum Mine of Volterra
	type = country_event
	title = flavor_flo.43.title
	desc = flavor_flo.43.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = FLO
		tag = TUS
		from = 1450.1.1
		to = 1499.12.30
		monthly_chance = 2
	}

	trigger = {
		owns = location:volterra
		location:viterbo = { raw_material = goods:alum }
		location:volterra = { raw_material = goods:alum }
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		location:volterra = {
			save_scope_as = target_location
		}
	}

	option = { #Abandon the mine
		name = flavor_flo.43.a
		scope:target_location = {
			change_raw_material = goods:marble
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:peasants
				}
				add_pop_satisfaction = pop_satisfaction_extreme_penalty
			}
		}
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_left }
		historical_option = yes
	}

	option = { #Increase mining efforts
		name = flavor_flo.43.b
		change_gold_effect = { scale = -12 }
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_right }
	}
}
```