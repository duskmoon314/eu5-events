## flavor_bng.3 汗·贾汉·阿里 - 哈利法塔巴德

**时间范围**：1410.1.1 - 1450.1.1（每月 2% 概率）

**触发条件**：
- 国家拥有 `khalifatabad` 地区。
- `khalifatabad` 地区的整合等级为 `core`（核心）。
- 国家宗教属于穆斯林宗教组 (`religion_group:muslim`)。
- 国家拥有 `bng_rupees` 科技。

**关键效果**：
- **选项 `flavor_bng.3.a`**：
  - 如果 `khalifatabad` 地区当前为 `rural_settlement`（乡村定居点）等级，则将其提升为 `town`（城镇）等级。
  - 为该地区增加 `development_mild_bonus`（温和发展度加成）。
  - 为该地区增加 `prosperity_severe_bonus`（显著繁荣度加成）。

**背景介绍**：
此事件模拟了15世纪早期孟加拉苏丹国（BNG）在巩固其核心领土哈利法塔巴德（Khalifatabad，今孟加拉国巴盖尔哈特地区）时，一位重要人物汗·贾汉·阿里的登场。他是一位来自撒马尔罕的穆斯林贵族、军事指挥官和行政官员，以其在孟加拉南部（特别是孙德尔本斯地区）的开拓、城市建设和水利工程而闻名。事件反映了在具备特定行政和宗教基础后，一位杰出人物的到来如何推动地方发展与繁荣。

**完整事件代码**：
```pdx
flavor_bng.3 = { #Khan Jahan Ali - Khalifatabad
	type = country_event
	title = flavor_bng.3.title
	desc = flavor_bng.3.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BNG
		from = 1410.1.1
		to = 1450.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_khan.name_jahan
			last_name = name_ali
			birth_location = location:samarkand #unknown
			religion = religion:sunni
			adm = 43
			dip = 76
			mil = 74
			birth_date = 1380.1.1
			estate = estate_type:nobles_estate
			save_scope_as = target_character
		}
	}

	trigger = {
		owns = location:khalifatabad
		location:khalifatabad = {
			integration_level = core
		}
		religion.group = religion_group:muslim
		has_advance = bng_rupees
	}

	option = {
		name = flavor_bng.3.a
		location:khalifatabad = {
			if = {
				limit = {
					location_rank = location_rank:rural_settlement
				}
				change_location_rank = location_rank:town
			}

			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}
}
```