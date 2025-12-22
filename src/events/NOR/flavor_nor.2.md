## flavor_nor.2 英厄·罗默与尼尔斯·亨里克松的婚姻

**时间范围**：1492.1.1 - 1498.1.1（每月 5% 概率）

**触发条件**：
- 控制尼达罗斯地区（`owns = location:nidaros`）

**关键效果**：
- **选项**：`flavor_nor.2.a`
  - 获得少量威望加成（`add_prestige = prestige_mild_bonus`）
  - 使尼尔斯·亨里克松与英厄·罗默结婚（`scope:niels = { marry_character = scope:inger }`）

**背景介绍**：
该事件模拟了15世纪末挪威贵族内部的一次重要联姻。事件创建了两位虚构但具有代表性的挪威贵族人物——英厄·罗默和尼尔斯·亨里克松，并促成了他们的结合。尼尔斯·亨里克松被赋予了“Gyldenlove”这一新创建的王朝姓氏。这次联姻旨在巩固贵族阶层（`estate_type:nobles_estate`）内部的权力与联盟，反映了当时欧洲贵族通过婚姻进行政治结盟的普遍做法。事件的发生地尼达罗斯（今特隆赫姆）是挪威历史上的重要宗教与政治中心。

**完整事件代码**：
```eu5
flavor_nor.2 = {
	type = country_event
	title = flavor_nor.2.title
	desc = flavor_nor.2.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = NOR
		from = 1492.1.1
		to = 1498.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:nidaros
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_named_dynasty = gyldenlove_dynasty

		create_character = {
			first_name = Inger
			last_name = Romer
			adm = 85
			dip = 85
			mil = 85
			female = yes
			fertility = 100
			estate = estate_type:nobles_estate
			culture = culture:norwegian
			birth_date = 1475
			birth_location = location:nidaros

			save_scope_as = inger
		}

		create_character = {
			first_name = name_nicholas
			last_name = Henriksson
			adm = 80
			dip = 70
			mil = 75
			fertility = 100
			dynasty = dynasty:gyldenlove_dynasty
			estate = estate_type:nobles_estate
			culture = culture:norwegian
			birth_date = 1455
			birth_location = location:nidaros

			save_scope_as = niels
		}

	}

	option = {
		name = flavor_nor.2.a
		add_prestige = prestige_mild_bonus
		scope:niels = { marry_character = scope:inger }

	}
}
```