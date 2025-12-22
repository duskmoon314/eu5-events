## flavor_gen.10 热那亚海军名将安德里亚·多里亚登场

**时间范围**：1520.1.1 - 1540.1.1（每月 5% 概率）

**触发条件**：
- 国家政府类型为 `government_type:republic`（共和国）。
- 国家海军传统值大于等于 40。

**关键效果**：
- **选项 A (历史选项)**：
  - 将事件中创建的安德里亚·多里亚（`target_character`）移动至本国。
- **选项 B**：
  - 获得少量政府点数加成（`add_government_power = government_power_mild_bonus`）。

**背景介绍**：
安德里亚·多里亚是文艺复兴时期热那亚共和国著名的海军将领和政治家。他以其卓越的军事才能和领导力，在热那亚与法国、神圣罗马帝国等势力的复杂博弈中扮演了关键角色，并一度成为热那亚的实际统治者。此事件模拟了这位传奇人物在特定历史时期，可能被共和国招募为其效力的历史可能性。

**完整事件代码**：
```pdx
flavor_gen.10 = {
	type = country_event
	fire_only_once = yes
	title = flavor_gen.10.title
	desc = flavor_gen.10.desc
	dynamic_historical_event = {
		tag = GEN
		from = 1520.1.1
		to = 1540.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_andrea
			dynasty = dynasty:doria_dynasty
			estate = estate_type:nobles_estate
			adm = 85
			dip = 80
			mil = 95
			add_trait = trait:ironside
			birth_date = 1466.11.30
			script = gen_andrea_doria
			create_in_limbo = yes
			save_scope_as = target_character
		}
	}
	
	trigger = {
		government_type = government_type:republic
		navy_tradition >= 40
	}

	option = {
		name = flavor_gen.10.a
		historical_option = yes
		scope:target_character = {
			move_country = root
		}
	}
	option = {
		name = flavor_gen.10.b
		add_government_power = government_power_mild_bonus
	}
}
```