## flavor_kie.9 安东·洛先科的艺术生涯

### 时间范围
**1755.1.1 - 1790.1.1**（每月 3% 概率）

### 触发条件
- 国家拥有或通过非宗主国附属国拥有 `hlukhiv` 地区。

### 关键效果
事件触发时，会立即创建一位名为 **安东·洛先科** 的画家角色，并将其保存为 `target_character`。同时，将当前统治者或摄政保存为 `target_character2`。

**选项 A (`flavor_kie.9.a`)**
- 将画家安东·洛先科移至本国。
- 社会价值观向 **个人主义** 方向偏移。
- 损失少量金钱。

**选项 B (`flavor_kie.9.b`)**
- **触发前提**：当前统治者或摄政拥有特质 `architectural_visionary`（建筑远见者）。
- 将画家安东·洛先科移至本国。
- 在首都创建一件名为 `kie_collection_of_paintings_from_anton_losenko` 的画作艺术品，品质为 75，艺术家为安东·洛先科。
- 损失中等数量金钱。

**选项 C (`flavor_kie.9.c`)**
- 社会价值观向 **集体主义** 方向偏移。
- 无声地处决画家安东·洛先科。

### 背景介绍
安东·洛先科（1737-1813）是乌克兰裔的俄罗斯画家，新古典主义艺术的先驱之一，被认为是俄罗斯历史绘画的奠基人。他出生于赫卢希夫（当时属于哥萨克酋长国），后在圣彼得堡艺术学院学习并任教。此事件模拟了这位重要艺术家在18世纪中后期登上历史舞台，以及其才华可能被不同立场的统治者接纳、赞助或忽视的多种可能性，反映了艺术发展与国家文化政策及社会价值观取向之间的互动。

### 完整事件代码
```plaintext
flavor_kie.9 = {
	type = country_event
	title = flavor_kie.9.title
	desc = flavor_kie.9.desc

	dynamic_historical_event = {
		tag = KIE
		tag = UKR
		tag = RUS
		from = 1755.1.1
		to = 1790.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		owns_or_non_sovereign_subject_owns = location:hlukhiv
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			estate = estate_type:burghers_estate
			first_name = name_anthony
			last_name = losenko
			artist = painter
			artist_skill = 0.8
			adm = 33
			dip = 40
			mil = 14
			culture = culture:ruthenian
			birth_date = 1737.8.10
			birth_location = location:hlukhiv
			save_scope_as = target_character
			script = kie_anton_losenko
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_kie.9.a

		scope:target_character ?= {
			move_country = root
		}

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_move_to_left
		}

		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_kie.9.b

		trigger = {
			ruler_or_regent ?= {
				has_trait = architectural_visionary
			}
		}

		scope:target_character ?= {
			move_country = root
		}

		capital ?= {
			create_art = {
				artist = scope:target_character
				key = kie_collection_of_paintings_from_anton_losenko
				quality = 75
				type = work_of_art_type:painting
			}
		}

		change_gold_effect = { scale = -3 }
	}

	option = {
		name = flavor_kie.9.c

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_move_to_right
		}

		kill_character_silently = scope:target_character
	}
}
```