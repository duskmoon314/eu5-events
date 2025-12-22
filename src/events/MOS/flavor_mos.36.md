## flavor_mos.36 莫斯科大公国继承人危机

**时间范围**：1530.1.1 - 1550.1.1（每月 20% 概率）

**触发条件**：
- 当前国家为 `MOS`（莫斯科大公国）或 `RUS`（俄罗斯）。
- 国家统治者必须满足以下条件：
  - 男性。
  - 已婚。
  - 没有在世的男性子嗣。
  - 年龄大于30岁。
- 国家 `c:LIT`（立陶宛）必须存在。
- 省份 `location:turov`（图罗夫）的所有者和控制者均为 `c:LIT`（立陶宛）。

**关键效果**：

**选项 A：flavor_mos.36.a**（历史选项）
- 统治者与当前配偶离婚，并与新创建的埃莉诺拉·格林斯卡娅结婚。
- 国家获得 `stability_mild_bonus`（轻度稳定性增益）。
- 阶层 `estate_type:clergy_estate`（神职人员阶层）的满意度获得 `estate_satisfaction_mild_penalty`（轻度惩罚）。
- 埃莉诺拉·格林斯卡娅和伊凡雷帝将加入我国。
- AI选择此选项的权重因子为 1。

**选项 B：flavor_mos.36.b**
- 秘密处决埃莉诺拉·格林斯卡娅和伊凡雷帝。
- 国家获得 `government_power_mild_penalty`（轻度政府力量惩罚）。
- 阶层 `estate_type:clergy_estate`（神职人员阶层）的满意度获得 `estate_satisfaction_severe_bonus`（大幅增益）。
- AI选择此选项的权重因子为 0.5。

**背景介绍**：
16世纪中叶，莫斯科大公国面临继承人危机。年过三十的瓦西里三世大公虽有配偶，但膝下无子，王朝传承岌岌可危。与此同时，出身于格林斯基家族的克里米亚鞑靼贵族女性埃莉诺拉·格林斯卡娅进入了政治视野。她的家族与立陶宛控制的图罗夫地区有所关联。这一事件模拟了莫斯科宫廷为解决继承人问题可能采取的政治联姻，其历史结果便是埃莉诺拉成为大公夫人，并生下了未来以铁腕统治著称的伊凡四世（伊凡雷帝）。

**完整事件代码**：
```pdx
flavor_mos.36 = {
	type = country_event
	fire_only_once = yes
	title = flavor_mos.36.title
	desc = flavor_mos.36.desc

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1530.1.1
		to = 1550.1.1
		monthly_chance = 20
	}

	trigger = {

		ruler ?= {
			is_female = no
			is_married = yes
			any_child = {
				is_female = no
				is_alive = yes
				count < 1
			}
			age_in_years > 30
		}
		country_exists = c:LIT
		location:turov = {
			owner = c:LIT
			controller = c:LIT
		}

	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		#event_illustration_estate_background_effect = { background = estate_type:crown_estate }

		ruler.first_spouse = {
			save_scope_as = current_wife
		}

		capital = {
			save_scope_as = target_location
		}

		create_character = {
			first_name = name_eleanor
			adm = 50
			dip = 72
			mil = 27
			fertility = 100
			female = yes
			dynasty = dynasty:glinski_dynasty
			estate = estate_type:nobles_estate
			age = 18
			religion = c:LIT.religion
			culture = culture:crimean
			birth_location = location:turov
			save_scope_as = eleanor_glinskaya
			script = mos_eleanor_glinskaya
			create_in_limbo = yes
		}

		create_character = {
			first_name = name_john
			nickname = the_terrible
			adm = 90
			dip = 25
			mil = 90
			age = 1
			birth_location = scope:target_location
			mother = scope:eleanor_glinskaya
			father = root.ruler
			save_scope_as = ivan_the_terrible
			script = mos_ivan_the_terrible
			create_in_limbo = yes
		}

		scope:ivan_the_terrible = {
			add_character_modifier = {
				modifier = terrible
				years = -1
				mode = add_and_extend
			}
		}

		root = { save_scope_as = target_root_country }

	}

	option = {
		name = flavor_mos.36.a
		historical_option = yes

		ruler = {
			divorce_character = scope:current_wife
			marry_character = scope:eleanor_glinskaya
		}

		add_stability = stability_mild_bonus

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_mild_penalty
		}

		custom_tooltip = {
			text = flavor_mos.36.tt1
			scope:eleanor_glinskaya = { move_country = root }
			scope:ivan_the_terrible = { move_country = root }
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.36.b

		hidden_effect = { kill_character_silently = scope:eleanor_glinskaya }
		hidden_effect = { kill_character_silently = scope:ivan_the_terrible }

		add_government_power = government_power_mild_penalty

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.36.historical_info

}
```