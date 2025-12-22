## flavor_kor.25 兰雪轩登场

**时间范围**：1581.1.1 - 1590.1.1（每月 10% 概率触发）

**触发条件**：
- 事件仅对标签为 `KOR`（朝鲜）的国家触发一次。
- 事件为动态历史事件，在指定时间范围内随机发生。

**关键效果**：
- **选项 A (flavor_kor.25.a)**：
    - 将事件创建的人物（兰雪轩）移动至本国。
    - 国家每年黄金收入减少 0.33。

- **选项 B (flavor_kor.25.b)**：
    - 增加少量威望 (`prestige_weak_bonus`)。
    - （隐藏效果）静默处决事件创建的人物（兰雪轩）。

**背景介绍**：
此事件模拟了朝鲜王朝中期著名女诗人许兰雪轩（허난설헌，本名许楚姬）登上历史舞台的场景。她出生于1563年，以其杰出的汉诗才华在朝鲜文学史上占有重要地位。事件发生在其成年后可能活跃的时期（1581-1590年），反映了朝鲜宫廷或贵族阶层对杰出文化人物的吸纳与抉择：是资助并引入这位才女（伴随经济成本），还是出于保守观念拒绝她（获得声望但失去人才）。

**完整事件代码**：
```pdx
flavor_kor.25 = {
	type = country_event
	title = flavor_kor.25.title
	desc = flavor_kor.25.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1581.1.1
		to = 1590.1.1
		monthly_chance = 10
	}

	image = "gfx/interface/illustrations/institutions/renaissance.dds"

	immediate = {
		hidden_effect = {
			if = {
				limit = {
					NOT = {
						dynasty_exists = yangcheon_heo_dynasty
					}
				}
				location:namgyeong = { create_dynasty_from_location = yangcheon_heo_dynasty }
			}
		}
		create_character = {
			estate = estate_type:nobles_estate
			first_name = name_nanseolheon
			dynasty = dynasty:yangcheon_heo_dynasty
			artist = writer
			artist_skill = { 0.7 0.80 }
			birth_date = 1563.6.1
			birth_location = location:myeongju #Old name for Gangneung
			create_in_limbo = yes
			female = yes
			save_scope_as = target_character
 		}
	}

	option = {
		name = flavor_kor.25.a

		scope:target_character = {
			move_country = ROOT
		}

		add_yearly_gold = -0.33
	}

	option = {
		name = flavor_kor.25.b

		add_prestige = prestige_weak_bonus
		hidden_effect = {
			kill_character_silently = {
				target = scope:target_character
			}
		}
	}
}
```