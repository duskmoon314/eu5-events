## flavor_pol.42 黑骑士扎维沙登场

**时间范围**：1410.1.1 - 1430.1.1（每月 5% 概率触发）

**触发条件**：
- 国家拥有 `sandomierz` 地区。
- 国家拥有君主。

**关键效果**：
- **选项 A：“我们深感荣幸” (历史选项)**
  - 社会价值观 `aristocracy_vs_plutocracy` 向左轻微移动。
  - 将创建的角色“扎维沙”招募至本国。
- **选项 B：“最好别这样”**
  - 获得少量威望惩罚 (`prestige_weak_penalty`)。
  - （隐藏效果）静默杀死创建的角色“扎维沙”。

**背景介绍**：
此事件模拟了波兰历史上著名的“黑骑士”扎维沙·恰尔内（Zawisza Czarny）的登场。扎维沙是15世纪初波兰的传奇骑士，以其卓越的军事才能、外交技巧和高尚的骑士精神闻名，被视为骑士美德的典范。事件发生在1410年至1430年间，正值波兰王国与条顿骑士团冲突及波兰-立陶宛联合发展的关键时期。扎维沙的加入能为波兰带来强大的军事领导力，而拒绝他则可能被视为对骑士精神的一种轻视。

**完整事件代码**：
```plaintext
flavor_pol.42 = {
	type = country_event

	title = flavor_pol.42.title
	desc = flavor_pol.42.desc
	dynamic_historical_event = {
		tag = POL
		from = 1410.1.1
		to = 1430.1.1
		monthly_chance = 5
	}
	fire_only_once = yes
	trigger = {
		owns = location:sandomierz
		has_ruler = yes
	}
	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		create_character = { #https://en.wikipedia.org/wiki/Zawisza_the_Black
			first_name = name_zawisza
			last_name = z_Garbowa
			adm = 33 dip = 59 mil = 82
			birth_date = 1370.1.1
			birth_location = location:sandomierz
			culture = culture:lesser_polish
			estate = estate_type:nobles_estate
			create_in_limbo = yes
			save_scope_as = target_character
		}
		scope:target_character = {
			add_character_modifier = {
				modifier = pol_paragon_of_chivalric_values_modifier
				years = -1
			}
		}
		ruler = {
			save_scope_as = ruler_scope
		}
	}

	option = {	#We are honored
		name = flavor_pol.42.a
		historical_option = yes

		change_societal_value = {
			type = aristocracy_vs_plutocracy
			value = societal_value_minor_move_to_left
		}
		scope:target_character = {
			move_country = ROOT
		}
	}

	option = {	#Better not
		name = flavor_pol.42.b
		add_prestige = prestige_weak_penalty
		hidden_effect = {
			kill_character_silently = {
				target = scope:target_character
				reason = vanished
			}
		}
	}
}
```