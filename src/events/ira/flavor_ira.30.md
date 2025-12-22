## flavor_ira.30 阿卜迪·贝格·设拉子的到来

**时间范围**  
1535.1.1 - 1580.1.1  
每月 3% 概率触发

**触发条件**  
- 当前统治者或其摄政时的继承人拥有王朝（`has_dynasty = yes`）

**关键效果**  
- **选项 A（`flavor_ira.30.a`）**  
  - 人物阿卜迪·贝格·设拉子加入我国  
  - 在首都创作编年史《Takmelat al-Akhbar》（品质 75）  
  - 文化获得轻微的文化影响力与传统文化加成  
  - 国库减少 2 金币

- **选项 B（`flavor_ira.30.b`）**  
  - 人物阿卜迪·贝格·设拉子加入我国  
  - 国家威望轻微下降  
  - 市民阶层满意度轻微下降

**背景介绍**  
阿卜迪·贝格·设拉子（1513–1580）是萨法维帝国时期著名的历史学家与诗人，出生于大不里士。他以其波斯语历史著作《Takmelat al-Akhbar》闻名，该书延续了前人的编年史传统，详细记录了萨法维王朝早期的历史事件。本事件模拟了这位学者在宫廷中寻求庇护或赞助的历史情境，玩家需决定是否资助其学术工作，并承担相应的经济或政治代价。

**完整事件代码**
```pdx
flavor_ira.30 = {
	type = country_event
	title = flavor_ira.30.title
	desc = flavor_ira.30.desc

	dynamic_historical_event = {
		tag = IRA
		from = 1535.1.1
		to = 1580.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		ruler_or_heir_if_regent ?= {
			has_dynasty = yes
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		create_character = {
			estate = estate_type:burghers_estate
			first_name = abdi_beg
			last_name = shirazi
			birth_date = 1513.5.3
			birth_location = location:tabriz
			adm = 63
			dip = 53
			mil = 14
			artist = writer
			artist_skill = 0.75
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_heir_if_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_ira.30.a

		scope:target_character = { move_country = root }
		capital ?= {
			create_art = {
				artist = scope:target_character
				key = takmelat_al_akhbar
				quality = 75
				type = work_of_art_type:chronicle
			}
		}

		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
			add_cultural_tradition = cultural_tradition_mild_bonus
		}

		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_ira.30.b

		scope:target_character = { move_country = root }
		add_prestige = prestige_mild_penalty

		add_estate_satisfaction = {
			type = estate_type:burghers_estate
			value = estate_satisfaction_mild_penalty
		}
	}
}
```