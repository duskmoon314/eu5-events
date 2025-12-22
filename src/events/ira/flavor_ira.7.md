## flavor_ira.7 伊斯坎达尔·蒙希的编年史

**时间范围**：1615.1.1 - 1635.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有变量 `iskander_munshi`。
- 变量 `iskander_munshi` 所代表的人物存活。
- 满足以下任一条件：
  - 国家当前拥有君主。
  - 国家当前或曾经拥有过“伟大统治者”。

**关键效果**：
- **选项 A**：
  - 获得大量政府力量。
  - 获得大量威望。
  - 在首都创建一件艺术品：
    - **艺术家**：变量 `iskander_munshi` 所代表的人物。
    - **主题**：当前（或“伟大”）统治者。
    - **品质**：80。
    - **类型**：编年史。
    - **标识**：`tarikhe_alamaraye_abbasi`（《阿拔斯世界史》）。
  - 移除变量 `iskander_munshi`。

**背景介绍**：
伊斯坎达尔·蒙希是萨法维帝国时期的一位著名历史学家。他最著名的作品《阿拔斯世界史》是一部关于萨法维王朝，特别是阿拔斯一世大帝统治时期的详尽编年史。该事件模拟了这位史学家受命或主动为当权者编纂史书的过程，其结果不仅为统治者带来了声望与权威，也为后世留下了一份珍贵的历史记录。

**完整事件代码**：
```pdx
flavor_ira.7 = {
	type = country_event
	fire_only_once = yes
	title = flavor_ira.7.title
	desc = flavor_ira.7.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = IRA
		from = 1615.1.1
		to = 1635.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = happy
		10 = interior
	}
	trigger = {
		has_variable = iskander_munshi
		var:iskander_munshi = {
			is_alive = yes
		}
		OR = {
			has_ruler = yes
			has_or_had_great_ruler = yes
		}
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		save_scope_as = target_country
		var:iskander_munshi = {
			save_scope_as = target_character
		}
		if = {
			limit = { has_or_had_great_ruler = yes }
			make_the_great_scope = { save_scope_as = target_ruler }
		}
		else = {
			ruler ?= {
				save_scope_as = target_ruler
			}
		}
	}

	option = {
		name = flavor_ira.7.a
		add_government_power = government_power_severe_bonus
		add_prestige = prestige_severe_bonus
		capital = {
			create_art = {
				artist = scope:target_character
				target = scope:target_ruler
				quality = 80
				type = work_of_art_type:chronicle
				key = tarikhe_alamaraye_abbasi
			}
		}
		remove_variable = iskander_munshi
	}
}
```