## flavor_jap.140 花之御所宫殿

**时间范围**：1375.1.1 - 1410.1.1，每月 6% 概率触发

**触发条件**：
- 国家拥有统治者。
- 国家拥有京都（Kyoto）地区。

**关键效果**：
- **历史选项**：此宫殿将作为足利权力的象征。
    - 文化获得轻微增益的文化影响力。
    - 国家获得轻微的威望加成。
    - 在京都地区创建一件艺术品：
        - 类型：宫殿
        - 关键标识：hana_no_gosho_palace
        - 品质：70

**背景介绍**：
花之御所是室町幕府第三代将军足利义满在京都建造的豪华宅邸和行政中心，象征着足利氏权力的顶峰与日本室町时代文化的繁荣。该事件反映了幕府通过兴建宏伟建筑来巩固权威、提升文化影响力的历史举措。

**完整事件代码**：
```pdx
flavor_jap.140 = { # Hana no Gosho Palace
	type = country_event
	title = flavor_jap.140.title
	desc = flavor_jap.140.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1375.1.1
		to = 1410.1.1
		monthly_chance = 6
	}

	trigger = {
		has_ruler = yes
		owns = location:kyoto
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
		location:kyoto = {
			save_scope_as = target_location
			create_art = {
				quality = 70
				type = work_of_art_type:palace
				key = hana_no_gosho_palace
			}
		}
	}

	option = { # This palace will serve as a symbol of Ashikaga power.
		name = flavor_jap.140.a
		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}
		add_prestige = prestige_mild_bonus
		show_as_tooltip = {
			location:kyoto = {
				create_art = {
					quality = 70
					type = work_of_art_type:palace
					key = hana_no_gosho_palace
				}
			}
		}
	}
}
```