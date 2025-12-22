## [flavor_pol.1100] 扬·扎莫伊斯基登场

**时间范围**：1560.1.1-1580.1.1（每月 10% 概率触发）

**触发条件**：
- 国家拥有克拉希尼斯塔夫（krasnystaw）地区。

**关键效果**：
- **选项 A (历史选项)**：
  - 国库减少 3 金币。
  - 人物“扬·扎莫伊斯基”加入我国。
- **选项 B**：
  - 国家声望小幅下降。
  - （隐藏效果）人物“扬·扎莫伊斯基”被移除。

**背景介绍**：
该事件模拟了波兰贵族、政治家扬·扎莫伊斯基（Jan Zamoyski）登上历史舞台的时刻。扎莫伊斯基是波兰立陶宛联邦黄金时代的重要人物，曾担任王室大法官和大指挥官，对联邦的政治、军事和外交政策产生了深远影响。事件设定在他成年后可能开始为国家服务的时期，反映了历史人物与其出生地的关联，以及国家对其才能的吸纳或忽视的不同选择。

**完整事件代码**：
```plaintext
flavor_pol.1100 = {#https://en.wikipedia.org/wiki/Jan_Zamoyski
	type = country_event
	title = flavor_pol.1100.title
	desc = flavor_pol.1100.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1560.1.1
		to = 1580.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:krasnystaw
	}

	image = "gfx/interface/illustrations/institutions/scientific_revolution.dds"

	immediate = {
		create_character = { #https://en.wikipedia.org/wiki/Jan_Zamoyski
			first_name = name_john
			adm = 82 dip = 64 mil = 21
			birth_date = 1542.3.19
			birth_location = location:krasnystaw
			religion = religion:catholic
			culture = culture:lesser_polish
			estate = estate_type:nobles_estate
			dynasty = dynasty:zamoyski_dynasty
			create_in_limbo = yes
			script = pol_john_zamoyski
			save_scope_as = john_zamoyski_scope
		}
	}

	option = {
		name = flavor_pol.1100.a

		historical_option = yes
		change_gold_effect = { scale = -3 }
		scope:john_zamoyski_scope = {
			move_country = root
		}

	}
	option = {
		name = flavor_pol.1100.b
		add_prestige = prestige_weak_penalty
		hidden_effect = { kill_character_silently = scope:john_zamoyski_scope }
	}
}
```