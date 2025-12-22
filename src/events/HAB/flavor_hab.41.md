## [flavor_hab.41] 安布拉斯城堡

### 时间范围
**1560.1.1 - 1600.1.1**  
在此时间段内，事件每月有 **1%** 的概率触发。

### 触发条件
- 国家必须 **拥有** 地点 `innsbruck`（因斯布鲁克）。

### 关键效果
**选项 A：`flavor_hab.41.a`**（历史选项）
- 设置变量 `unlocked_ambras_castle`。
- 获得 **适度的合法性加成**（`legitimacy_mild_bonus`）。
- 在 `innsbruck`（因斯布鲁克）地点 **建造建筑** `ambras_castle`（安布拉斯城堡）。

**选项 B：`flavor_hab.41.b`**
- 获得 **适度的合法性惩罚**（`legitimacy_mild_penalty`）。

### 背景介绍
该事件反映了哈布斯堡王朝在16世纪后期对蒂罗尔地区因斯布鲁克的安布拉斯城堡进行扩建与美化的历史。城堡最初建于10世纪，1563年至1595年间，在斐迪南二世大公（Archduke Ferdinand II）的主持下，城堡被改建为文艺复兴风格的宫殿，并成为其收藏艺术珍品和兵器的场所，象征着哈布斯堡家族的权力、文化与艺术庇护。

### 完整事件代码
```plaintext
flavor_hab.41 = { #The Ambras Castle
	type = country_event
	title = flavor_hab.41.title
	desc = flavor_hab.41.desc

	fire_only_once = yes

	historical_info = flavor_hab.41.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1560.1.1
		to = 1600.1.1
		monthly_chance = 1
	}

	immediate = {
		ruler = {
			save_scope_as = target_ruler
		}
	}

	trigger = {
		owns = location:innsbruck
	}

	option = {
		name = flavor_hab.41.a
		historical_option = yes
		set_variable = unlocked_ambras_castle
		add_legitimacy = legitimacy_mild_bonus
		location:innsbruck = {
			construct_building = {
				building_type = building_type:ambras_castle
			}
		}
	}

	option = {
		name = flavor_hab.41.b
		add_legitimacy = legitimacy_mild_penalty
	}
}
```