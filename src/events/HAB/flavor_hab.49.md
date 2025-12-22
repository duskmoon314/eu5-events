## flavor_hab.49 格奥尔格·坦施泰特登场

**时间范围**：1515.1.1 - 1535.1.1（每月 10% 概率触发）

**触发条件**：
- 控制 `vienna`（维也纳）地区。

**关键效果**：
- **选项 A (flavor_hab.48.a)**：
  - 花费 3 个月收入。
  - 人物 `格奥尔格·坦施泰特` 加入我国。

- **选项 B (flavor_hab.48.b)**：
  - 获得少量威望惩罚。
  - （隐藏效果）人物 `格奥尔格·坦施泰特` 被静默处决。

**背景介绍**：
格奥尔格·坦施泰特（1482-1535）是文艺复兴时期一位来自施瓦本的天文学家、数学家和人文主义者。他曾在维也纳大学学习并任教，是当时重要的科学人物，尤其在天文历法改革方面有所贡献。此事件模拟了哈布斯堡君主国（奥地利）在16世纪初招揽这位学者为其宫廷服务的历史可能性。

**完整事件代码**：
```plaintext
flavor_hab.49 = { #Georg Tannstetter
	type = country_event
	title = flavor_hab.49.title
	desc = flavor_hab.49.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1515.1.1
		to = 1535.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:vienna
	}

	immediate = {
		create_character = {
			first_name = name_george
			last_name = Tannstetter
			birth_date = 1482.4.1
			birth_location = location:neuburg_an_der_donau
			estate = estate_type:burghers_estate
			adm = { 60 80 }
			dip = { 20 80 }
			mil = { 20 40 }
			culture = culture:swabian
			save_scope_as = target_character
			script = hab_tannstetter
			create_in_limbo = yes
			artist_skill = 0.80
			artist = painter
		}
	}

	option = {
		name = flavor_hab.48.a
		change_gold_effect = { scale = -3 }
        scope:target_character = {
            move_country = root
		}
	}

	option = {
		name = flavor_hab.48.b
		add_prestige = prestige_mild_penalty
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```