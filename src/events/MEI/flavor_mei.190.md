## flavor_mei.190 莱比锡辩论

### 时间范围
**1515.1.1 - 1540.1.1**，每月有 **1%** 的概率触发。

### 触发条件
- 国家拥有莱比锡（`location:leipzig`）地区。
- 路德宗（`religion:lutheran`）在游戏中已启用（`is_religion_enabled = yes`）。

### 关键效果
**选项 A (历史选项)**
- 教士阶层满意度大幅下降（`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_penalty }`）。
- 隐藏效果：静默移除事件创建的两个人物（安德烈亚斯·卡尔施塔特和约翰·迈尔·冯·埃克）。

**选项 B**
- 人物 **约翰·迈尔·冯·埃克** 加入我国（`scope:target_character2 = { move_country = root }`）。
- 宗教影响力大幅提升（`add_religious_influence = religious_influence_severe_bonus`）。
- 社会价值观向 **创新** 方向大幅移动（`change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_left }`）。
- 社会价值观向 **人文主义** 方向大幅移动（`change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_left }`）。
- 隐藏效果：静默移除人物安德烈亚斯·卡尔施塔特。

**选项 C**
- 人物 **安德烈亚斯·卡尔施塔特** 加入我国（`scope:target_character = { move_country = root }`）。
- 宗教影响力大幅下降（`add_religious_influence = religious_influence_severe_penalty`）。
- 社会价值观向 **传统** 方向大幅移动（`change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_right }`）。
- 社会价值观向 **灵性主义** 方向大幅移动（`change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_right }`）。
- 隐藏效果：静默移除人物约翰·迈尔·冯·埃克。

### 背景介绍
莱比锡辩论（1519年）是宗教改革早期的一场关键神学论战，由萨克森选帝侯智者腓特烈三世发起。辩论在萨克森的莱比锡举行，主要在新教改革家安德烈亚斯·卡尔施塔特与马丁·路德，同代表天主教立场的约翰·迈尔·冯·埃克之间展开。这场辩论的核心议题涉及教皇权威、赎罪券和教会传统，它加剧了新教与天主教之间的裂痕，并推动了路德思想的传播，是宗教改革史上的一个里程碑事件。

### 完整事件代码
```pdx
flavor_mei.190 = { #The Leipzig Debate
	type = country_event
	title = flavor_mei.190.title
	desc = flavor_mei.190.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MEI
		tag = SAX
		from = 1515.1.1
		to = 1540.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		create_character = {
			first_name = name_andrew
			last_name = Karlstadt
			birth_date = 1486.1.1
			birth_location = location:karlstadt
			estate = estate_type:clergy_estate
			adm = { 40 75 }
			dip = { 40 75 }
			mil = { 10 50 }
			culture = culture:east_franconian
			save_scope_as = target_character
			create_in_limbo = yes
		}
		create_character = {
			first_name = name_john
			last_name = Maier_von_Eck
			birth_date = 1486.11.13
			birth_location = location:memmingen
			estate = estate_type:clergy_estate
			adm = { 40 75 }
			dip = { 40 75 }
			mil = { 10 50 }
			culture = culture:swabian
			save_scope_as = target_character2
			create_in_limbo = yes
		}
	}

	trigger = {
		owns = location:leipzig
		religion:lutheran = {
			is_religion_enabled = yes
		}
	}

	option = {
		name = flavor_mei.190.a
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_penalty }
		hidden_effect = {
   			kill_character_silently = scope:target_character
			kill_character_silently = scope:target_character2
  		}
	}

	option = {
		name = flavor_mei.190.b
		scope:target_character2 = {
			move_country = root
		}
		add_religious_influence = religious_influence_severe_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_left }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_left }
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}

	option = {
		name = flavor_mei.190.c
		scope:target_character = {
			move_country = root
		}
		add_religious_influence = religious_influence_severe_penalty
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_right }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_right }
		hidden_effect = {
			kill_character_silently = scope:target_character2
  		}
	}
}
```