## flavor_tur.158 诗人女王

**时间范围**：1745.1.1 - 1770.1.1（每月 15% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组 (`religion.group = religion_group:muslim`)

**关键效果**：
- **选项 A (历史选项)**：
  - 静默移除创建的人物 `fitnat_hanim`。
  - 教士阶层满意度小幅提升 (`estate_satisfaction_mild_bonus`)。
  - 社会价值观“传统主义 vs 创新”向左小幅移动 (`societal_value_tiny_move_to_left`)，即更偏向传统主义。
- **选项 B**：
  - 将创建的人物 `fitnat_hanim` 移动至本国。
  - 获得威望小幅提升 (`prestige_mild_bonus`)。
  - 社会价值观“神秘主义 vs 法理学”向左小幅移动 (`societal_value_tiny_move_to_left`)，即更偏向神秘主义。
  - 教士阶层满意度小幅降低 (`estate_satisfaction_mild_penalty`)。

**背景介绍**：
此事件模拟了奥斯曼帝国（TUR）在18世纪中叶，一位杰出的女诗人——菲娜特·哈尼姆（Fitnat Hanım）可能登上历史舞台的时刻。她以笔名“Zübeyde”闻名，是当时重要的文学人物。事件反映了在传统伊斯兰社会背景下，一位拥有才华的女性在宗教与文学领域可能带来的影响，以及统治阶层对此可能采取的两种不同态度：一种是遵循历史轨迹，另一种则是让她更直接地服务于国家，但这可能引发宗教阶层的不满。

**完整事件代码**：
```pdx
flavor_tur.158 = { #The Queen of the Poets
	type = country_event
	title = flavor_tur.158.title
	desc = flavor_tur.158.desc

	historical_info = flavor_tur.158.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1745.1.1
		to = 1770.1.1
		monthly_chance = 15
	}

	trigger = {

		religion.group = religion_group:muslim
	}

	immediate = {
		create_character = {
			first_name = name_zubeyde
			last_name = name_fitnat
			adm = 30
			dip = 40
			mil = 0
			artist_skill = 0.85
			artist = writer
			female = yes
			culture = culture:turkish_culture
			religion = religion:sunni
			estate = estate_type:clergy_estate
			birth_location = location:constantinople
			birth_date = 1725
			script = tur_fitnat_hanim
			save_scope_as = fitnat_hanim
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_tur.158.a
		historical_option = yes

		hidden_effect = {
   			kill_character_silently = scope:fitnat_hanim
  		}

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_tiny_move_to_left
		}
	}

	option = {
		name = flavor_tur.158.b

		scope:fitnat_hanim = { move_country = root }
		add_prestige = prestige_mild_bonus

		change_societal_value = { type =mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}

}
```