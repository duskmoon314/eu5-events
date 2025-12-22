## flavor_dan.17 佩德·格里芬费尔德

**时间范围**：1673.1.1 - 1693.1.1 （每月 2% 概率）

**触发条件**：
- 拥有哥本哈根地区 (`location:kobenhavn`)
- 社会价值观“贵族制 vs 财阀制” (`societal_value:aristocracy_vs_plutocracy`) 大于等于0

**关键效果**：
- **选项 A (历史选项)**：
  - 将创建的人物 `target_character` 移入本国。
  - 增加市民阶层 (`estate_type:burghers_estate`) 的阶层满意度 (`estate_satisfaction_mild_bonus`)。
  - 社会价值观“个人主义 vs 集体主义” (`individualism_vs_communalism`) 向左移动 (`societal_value_move_to_left`)。
- **选项 B**：
  - 减少市民阶层 (`estate_type:burghers_estate`) 的阶层满意度 (`estate_satisfaction_mild_penalty`)。
  - 社会价值观“贵族制 vs 财阀制” (`aristocracy_vs_plutocracy`) 向左移动 (`societal_value_move_to_left`)。
  - 将创建的人物 `target_character` 流放 (`banish_character`)。

**背景介绍**：
佩德·格里芬费尔德是17世纪丹麦著名的政治家、法学家和外交家，被认为是丹麦历史上最伟大的政治家之一。他出身市民阶层，凭借其卓越的行政和外交才能，在国王克里斯蒂安五世时期迅速崛起，担任大法官等重要职务，并主导了多项重要的法律和行政改革。然而，他的权力和改革触动了贵族阶层的利益，最终导致其失势、审判和长期监禁。此事件模拟了这位关键人物在特定历史时期登场，以及国家对其才能和背景的不同态度所带来的政治与社会影响。

**完整事件代码**：
```plaintext
flavor_dan.17 = { #Peder Griffenfeld
	type = country_event
	title = flavor_dan.17.title
	desc = flavor_dan.17.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1673.1.1
		to = 1693.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_peter
			last_name = Griffenfeld
			adm = 82
			dip = 85
			mil = 56
			birth_date = 1635.8.24
			birth_location = location:kobenhavn
			estate = estate_type:burghers_estate
			culture = culture:danish
			save_scope_as = target_character
			script = dan_griffenfeld
			create_in_limbo = yes
		}
	}

	trigger = {
		owns = location:kobenhavn
		societal_value:aristocracy_vs_plutocracy >= 0
	}

	option = {
		name = flavor_dan.17.a
		historical_option = yes

		scope:target_character = { move_country = root }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = { type = individualism_vs_communalism value = societal_value_move_to_left }
	}

	option = {
		name = flavor_dan.17.b

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_left }

		scope:target_character = { banish_character = yes }
	}
}
```