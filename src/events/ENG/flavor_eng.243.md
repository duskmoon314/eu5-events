## [flavor_eng.243] 伊丽莎白·蒙塔古登场

### 时间范围
1750.1.1 - 1780.1.1，每月 5% 概率

### 触发条件
- 满足以下任一条件：
  1. 拥有变量 `restoration_comedy_allowed` **且** 社会价值观 `传统主义 vs 创新` ≥ 0
  2. 社会价值观 `传统主义 vs 创新` ≥ 20

### 关键效果
**选项 A (历史选项)**
- 无具体数值变化，仅显示自定义提示文本 `flavor_eng.243.tt1`。

**选项 B**
- 社会价值观 `传统主义 vs 创新` 向左移动（即向传统主义方向偏移）。
- 隐藏效果：静默杀死角色 `伊丽莎白·蒙塔古`。

### 背景介绍
此事件模拟了18世纪中后期英国社会文化领域的关键人物——伊丽莎白·蒙塔古的登场。她作为一位作家和贵族沙龙的女主人，是当时“蓝袜社”文学圈子的核心人物，代表了启蒙时代英国上层社会在文化创新与传统之间的张力。事件的发生与英国（或其后继者大不列颠）的社会价值观倾向密切相关，玩家需要在接纳文化创新人物或回归传统之间做出选择。

### 完整事件代码
```pdx
flavor_eng.243 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.243.title
	desc = flavor_eng.243.desc

	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1750.1.1
		to = 1780.1.1
		monthly_chance = 5
	}

	trigger = {

		OR = {
			AND = {
				has_variable = restoration_comedy_allowed
				societal_value:traditionalist_vs_innovative >= 0
			}
			societal_value:traditionalist_vs_innovative >= 20
		}

	}
	image = "gfx/interface/illustrations/institutions/renaissance.dds"
	immediate = {

		create_character = {
			first_name = name_elizabeth
			last_name = Montagu
			estate = estate_type:nobles_estate
			adm = 41
			dip = 66
			mil = 15
			birth_date = 1718.1.1
			artist_skill = 0.9
			artist = writer
			female = yes
			birth_location = location:york
			script = eng_elizabeth_montagu
			save_scope_as = elizabeth_montagu
		}

		location:york = { save_scope_as = target_location }

	}

	option = {
		name = flavor_eng.243.a
		historical_option = yes

		custom_tooltip = flavor_eng.243.tt1

	}

	option = {
		name = flavor_eng.243.b

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}

		hidden_effect = { kill_character_silently = scope:elizabeth_montagu }

	}

	historical_info = flavor_eng.243.historical_info

}
```