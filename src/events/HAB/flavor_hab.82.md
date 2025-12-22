## flavor_hab.82 约翰·安东·冯·佩尔根登场

**时间范围**：1760.1.1 - 1775.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有统治者 (`has_ruler = yes`)

**关键效果**：
- **选项 A (flavor_hab.82.a)**：
    - 将新创建的人物约翰·安东·冯·佩尔根移入本国。
    - 获得大量政府力量 (`government_power_severe_bonus`)。
    - 社会价值观向“传统主义”方向移动 (`societal_value_move_to_right`)。

- **选项 B (flavor_hab.82.b)**：
    - 损失大量政府力量 (`government_power_severe_penalty`)。
    - 社会价值观向“创新”方向移动 (`societal_value_move_to_left`)。
    - （隐藏效果）静默处决新创建的约翰·安东·冯·佩尔根人物。

**背景介绍**：
此事件模拟了18世纪中后期奥地利哈布斯堡君主国（HAB）的一位重要人物——约翰·安东·冯·佩尔根（Johann Anton von Pergen）登上历史舞台的可能性。佩尔根是一位出生于维也纳的官僚和政治家，以其在行政管理和外交方面的才能而闻名。事件反映了当时君主国在治理上面临的选择：是启用这位能力出众但可能代表传统势力的官僚来强化统治，还是拒绝他并承担相应的政治代价，同时推动社会向更创新的方向发展。

**完整事件代码**：
```pdx
flavor_hab.82 = { #Johann Anton von Pergen
	type = country_event
	title = flavor_hab.82.title
	desc = flavor_hab.82.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1760.1.1
		to = 1775.1.1
		monthly_chance = 1
	}

	trigger = {
		has_ruler = yes
	}

	immediate = {
		ruler = { save_scope_as = target_ruler }
		create_character = {
			first_name = name_john.name_anthony
			last_name = von_Pergen
			birth_date = 1725.2.15
			birth_location = location:vienna
			estate = estate_type:burghers_estate
			adm = { 70 90 }
			dip = { 70 90 }
			mil = { 20 40 }
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_hab.82.a
        scope:target_character = {
            move_country = root
        }
		add_government_power = government_power_severe_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_right }
	}

	option = {
		name = flavor_hab.82.b
		add_government_power = government_power_severe_penalty
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_left }
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```