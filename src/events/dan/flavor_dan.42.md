## [flavor_dan.42] 拆除阿布萨隆城堡

### 时间范围
- 事件触发时间范围：未指定具体日期范围（代码中未定义 `from` 和 `to` 字段）
- 触发概率：未指定每月概率（代码中未定义 `monthly_chance` 字段）

### 触发条件
- 事件仅能触发一次（`fire_only_once = yes`）
- 触发条件未在代码中明确指定（代码中未定义 `trigger` 字段）

### 关键效果
- **选项 A**（`flavor_dan.42.a`）：
  - 国家威望轻微下降（`add_prestige = prestige_mild_penalty`）
  - 在哥本哈根地区（`location:kobenhavn`）摧毁一座城堡建筑（`destroy_building = "building(building_type:castle|owner)"`）

### 背景介绍
该事件涉及拆除位于哥本哈根的阿布萨隆城堡。阿布萨隆城堡是丹麦历史上的一座重要城堡，由大主教阿布萨隆于12世纪建造，曾是哥本哈根的核心防御建筑。随着城市发展和军事需求的变化，城堡可能因战略调整、维护成本或城市规划等原因被拆除，这一决策往往伴随着对国家威望的影响。

### 完整事件代码
```plaintext
flavor_dan.42 = { #Demolition of the Absalon's Castle
	type = country_event
	title = flavor_dan.42.title
	desc = flavor_dan.42.desc

	fire_only_once = yes

	immediate = {
		location:kobenhavn = {
		save_scope_as = target_location
		}
	}

	option = {
		name = flavor_dan.42.a
		add_prestige = prestige_mild_penalty
		location:kobenhavn = {
			destroy_building = "building(building_type:castle|owner)"
		}
	}
}
```