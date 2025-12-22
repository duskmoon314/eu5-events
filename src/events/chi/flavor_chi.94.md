## flavor_chi.94 元朝艺术大师

**时间范围**：1337.1.1 - 1360.1.1（每月 3% 概率）

**触发条件**：
- 国家是元朝中国 (`is_yuan_china = yes`)

**关键效果**：
- **选项 A (历史选项)**：
  - 文化：增加轻微惩罚的文化影响 (`cultural_influence_mild_penalty`) 和文化传统 (`cultural_tradition_mild_penalty`)。
  - 增加轻微声望奖励 (`prestige_mild_bonus`)。
  - 为目标人物吴镇添加持续终身的特质 `chi_artistic_master_of_the_yuan_dynasty`。
  - 将人物吴镇移动至本国。
  - 调整前改革修正器 (`chi_adjust_pre_rtr_modifiers`) 值为 `0.1`。
  - 社会价值观 `sinicized_vs_unsinicized` 轻微向左移动 (`societal_value_minor_move_to_left`)。
- **选项 B**：
  - 文化：增加轻微奖励的文化影响 (`cultural_influence_mild_bonus`) 和文化传统 (`cultural_tradition_mild_bonus`)。
  - 静默处决人物吴镇 (`kill_character_silently`)。
  - 调整前改革修正器 (`chi_adjust_pre_rtr_modifiers`) 值为 `-0.05`。
  - 社会价值观 `sinicized_vs_unsinicized` 轻微向右移动 (`societal_value_minor_move_to_right`)。

**背景介绍**：
此事件模拟了元朝时期，一位杰出的艺术家吴镇的出现及其对朝廷的影响。吴镇出生于西宁，精通绘画，其艺术才华代表了当时多元文化交融下的成就。作为市民阶层的代表，他的命运取决于朝廷对其艺术价值的态度：是接纳并尊崇他为“元朝艺术大师”，以提升文化声望但可能加剧文化冲突；还是拒绝其影响，以维护更纯粹的文化传统。

**完整事件代码**：
```pdx
flavor_chi.94 = {
	type = country_event
	title = flavor_chi.94.title
	desc = flavor_chi.94.desc
	historical_info = flavor_chi.94.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1337.1.1
		to = 1360.1.1
		monthly_chance = 3
	}

	trigger = {
		is_yuan_china = yes
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		create_character = {
			first_name = name_zhen4
			last_name = name_wu
			adm = { 25 100 }
			dip = { 25 100 }
			mil = { 25 100 }
			artist = artist_type:painter
			artist_skill = { 0.25 0.9 }
			birth_date = 1280.5.2
			birth_location = location:xining
			culture = culture:liang_culture
			religion = religion:sanjiao
			estate = estate_type:burghers_estate
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_chi.94.a

		historical_option = yes

		culture ?= {
			add_cultural_influence = cultural_influence_mild_penalty
			add_cultural_tradition = cultural_tradition_mild_penalty
		}

		add_prestige = prestige_mild_bonus

		scope:target_character = {
			add_character_modifier = {
				modifier = chi_artistic_master_of_the_yuan_dynasty
				years = -1
			}
		}
		scope:target_character = { move_country = root }
		chi_adjust_pre_rtr_modifiers = { value = 0.1 }
		change_societal_value = {
			type = sinicized_vs_unsinicized
			value = societal_value_minor_move_to_left
		}
	}

	option = {
		name = flavor_chi.94.b

		culture ?= {
			add_cultural_influence = cultural_influence_mild_bonus
			add_cultural_tradition = cultural_tradition_mild_bonus
		}
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
		chi_adjust_pre_rtr_modifiers = { value = -0.05 }
		change_societal_value = {
			type = sinicized_vs_unsinicized
			value = societal_value_minor_move_to_right
		}
	}
}
```