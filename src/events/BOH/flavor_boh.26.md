## flavor_boh.26 圣瓦茨拉夫王冠

**时间范围**：1340.1.1 - 1375.12.30（每月 1% 概率）

**触发条件**：
- 控制所有波希米亚、摩拉维亚和西里西亚地区。
- 政府类型为君主制。
- 拥有统治者。

**关键效果**：
- **选项 A (flavor_boh.26.a)**：
  - 花费大量金钱（-6 倍规模）。
  - 在布拉格创建一件王权类艺术品“圣瓦茨拉夫王冠”，品质为 80。
  - 获得大量政府力量加成。
  - 设置变量 `boh_force_crown_st_wenceslas`。
  - 触发事件 `flavor_boh.31`（非静默）。
- **选项 B (flavor_boh.26.b)**：
  - 向教士阶层支付相当于国家两倍月收入的金钱。
  - 花费中等金钱（-4 倍规模）。
  - 在布拉格创建一件王权类艺术品“圣瓦茨拉夫王冠”，品质为 80。
  - 获得少量政府力量加成。
  - 设置变量 `boh_force_crown_st_wenceslas`。
  - 触发事件 `flavor_boh.31`（静默）。
- **选项 C (flavor_boh.26.c)**：
  - 遭受大量政府力量惩罚。

**背景介绍**：
该事件模拟了波希米亚王国在14世纪中期委托制作圣瓦茨拉夫王冠的历史时刻。圣瓦茨拉夫是波希米亚的守护圣人，其王冠是波希米亚王权的重要象征。事件中，统治者需要决定如何资助这项重要的艺术与政治工程，不同的选择将影响国家财政、与各阶层的关系以及王权的威望。

**完整事件代码**：
```pdx
flavor_boh.26 = { #The Crown of Saint Wenceslas
	hide_portraits = yes
	type = country_event
	title = flavor_boh.26.title
	desc = flavor_boh.26.desc

	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = BOH
		from = 1340.1.1
		to = 1375.12.30
		monthly_chance = 1
	}

	trigger = {
		control_all_bohemia_moravia_silesia_trigger = yes
		government_type = government_type:monarchy
		has_ruler = yes
	}

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			age = 28
			artist = sculptor
			estate = estate_type:burghers_estate
			artist_skill = 0.74
			save_scope_as = target_artist
		}

		ruler_or_regent = { save_scope_as = target_character }
	}

	option = {
		name = flavor_boh.26.a

		change_gold_effect = { scale = -6 }
		location:prague = {
			create_art = {
				artist = scope:target_artist
				type = work_of_art_type:regalia
				quality = 80
				key = crown_st_wenceslas_key
			}
		}
		add_government_power = government_power_extreme_bonus
		custom_tooltip = {
			text = wear_st_wenceslas_crown_tt
			set_variable = boh_force_crown_st_wenceslas
		}
		trigger_event_non_silently = { id = flavor_boh.31 }
	}

	option = {
		name = flavor_boh.26.b

		add_gold_to_estate = {
			estate_type = estate_type:clergy_estate
			value = {
				value = root.monthly_income_trade_and_tax
				multiply = -2
			}
		}
		change_gold_effect = { scale = -4 }

		location:prague = {
			create_art = {
				artist = scope:target_artist
				type = work_of_art_type:regalia
				quality = 80
				key = crown_st_wenceslas_key
			}
		}

		add_government_power = government_power_weak_bonus
		set_variable = boh_force_crown_st_wenceslas
		trigger_event_silently = { id = flavor_boh.31 }
	}

	option = {
		name = flavor_boh.26.c

		add_government_power = government_power_extreme_penalty

	}
}
```