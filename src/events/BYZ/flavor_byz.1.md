## flavor_byz.1 威尼斯归还圣物

**时间范围**：1300.1.1 - 1550.1.1，每月 50% 概率触发

**触发条件**：
- 国家拥有威尼斯（Venice）地区。
- 国家拥有君士坦丁堡（Constantinople）地区。

**关键效果**：
- **选项 A (flavor_byz.1.a)**：
  - 将威尼斯地区内所有源自君士坦丁堡的艺术品移回君士坦丁堡。
  - 威尼斯地区获得极度繁荣惩罚。
  - 威尼斯地区获得持续15年的“威尼斯惩戒”修正。
- **选项 B (flavor_byz.1.b)**：
  - 国家获得严重威望加成。
  - 威尼斯地区获得严重繁荣惩罚。

**背景介绍**：
在拜占庭帝国收复故都君士坦丁堡并控制威尼斯后，如何处理威尼斯在第四次十字军东征期间从君士坦丁堡掠夺的大量圣物与艺术品成为一个重要议题。帝国可以选择要求威尼斯归还这些具有重大宗教与文化意义的珍宝，以彰显正统与威严，也可以选择通过其他方式施加惩罚并提升自身声望。

**完整事件代码**：
```pdx
flavor_byz.1 = {
	type = country_event
	title = flavor_byz.1.title
	desc = flavor_byz.1.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BYZ
		from = 1300.1.1
		to = 1550.1.1
		monthly_chance = 50
	}

	trigger = {
		owns = location:venice
		owns = location:constantinople
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_byz.1.a

		location:venice = {
			every_work_of_art_in_location = {
				limit = {
					origin = location:constantinople
				}
				move_art = location:constantinople
			}
			change_prosperity = prosperity_extreme_penalty
			add_location_modifier = { modifier = chastening_of_venice years = 15 mode = add_and_extend }
		}
	}
	option = {
		name = flavor_byz.1.b

		add_prestige = prestige_severe_bonus
		location:venice = { change_prosperity = prosperity_severe_penalty }
	}
}
```