## flavor_ira.16 宫廷诗人与《列王纪》

### 时间范围
**1450.1.1 - 1837.1.1**，每月 **5%** 概率触发。

### 触发条件
- 国家拥有统治者。
- 国家拥有至少 **1** 位艺术家。
- 至少存在一位 **作家** 类型的艺术家，且其技能 **大于 0.8**。

### 关键效果
**选项：flavor_ira.16.a**
- 在首都创建一件艺术作品：
  - 艺术家：触发事件时选中的作家。
  - 品质：80。
  - 类型：编年史。
  - 关键标识：`shahnameh`（《列王纪》）。
- 为国家主流文化添加文化传统：`cultural_tradition_severe_bonus`。
- 为选中的作家角色添加永久性角色修正：`ira_well_renowned_artist`。

### 背景介绍
此事件模拟了波斯（伊朗）宫廷对文学艺术的赞助，特别是对史诗巨著《列王纪》（Shahnameh）创作传统的延续。《列王纪》由诗人菲尔多西于11世纪完成，是波斯民族的神话与历史史诗，对波斯语言、文化和身份认同产生了深远影响。在游戏时间线内，一位技艺高超的宫廷诗人可能受命创作新的编年史或史诗作品，以颂扬统治者的功绩、巩固王朝的合法性，并强化波斯的文化传统与民族自豪感。

### 完整事件代码
```txt
flavor_ira.16 = {
	hide_portraits = yes
	type = country_event
	title = flavor_ira.16.title
	desc = flavor_ira.16.desc
	dynamic_historical_event = {
		tag = IRA
		from = 1450.1.1
		to = 1837.1.1
		monthly_chance = 5
	}
	fire_only_once = yes
	trigger = {
		has_ruler = yes
		num_artists > 0
		any_artist = {
			artist_type = writer
			artist_skill > 0.8
		}
	}
	illustration_tags = {
        10 = regular
        10 = exterior
    }
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = target_ruler
		}
		random_artist = {
			limit = {
				artist_type = writer
				artist_skill > 0.8
			}
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ira.16.a
		capital = {
			create_art = {
				artist = scope:target_character
				quality = 80
				type = work_of_art_type:chronicle
				key = shahnameh
			}
		}
		culture = {
			add_cultural_tradition = cultural_tradition_severe_bonus
		}
		scope:target_character = {
			add_character_modifier = {
				modifier = ira_well_renowned_artist
				years = modifier_duration_permanent
				mode = add_and_extend
			}
		}
	}
}
```