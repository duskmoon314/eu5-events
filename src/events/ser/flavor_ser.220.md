## [flavor_ser.220] 帕尔曼·布拉赫特登场

**时间范围**：1340.1.1 - 1363.1.1（每月 10% 概率）

**触发条件**：
- 角色 `ser_stefan_dusan` 必须存活。
- 角色 `ser_stefan_dusan` 必须是当前国家的统治者。

**关键效果**：
- **选项**：`flavor_ser.220.a`
  - 为军队添加传统 `army_tradition_severe_bonus`。
  - 将创建的角色 `target_character` 移动至当前国家。
  - 为该角色添加一个持续时间为 `-1` 天（即永久）的修正 `refuses_to_serve_in_cabinet`。

**背景介绍**：
该事件模拟了德意志裔骑士帕尔曼·布拉赫特（Palman Bracht）在14世纪中期为塞尔维亚帝国统治者斯特凡·杜尚效力的历史。布拉赫特作为一名经验丰富的军事指挥官，他的加入旨在增强塞尔维亚的军事力量与传统。

**完整事件代码**：
```plaintext
flavor_ser.220 = { #Palman Bracht
	type = country_event
	title = flavor_ser.220.title
	desc = flavor_ser.220.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SER
		from = 1340.1.1
		to = 1363.1.1
		monthly_chance = 10
	}

	trigger = {
		character:ser_stefan_dusan = {
			is_alive = yes
			is_ruler = yes
		}
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		create_character = {
			first_name = name_palman
			last_name = Bracht
			birth_date = 1290.4.5
			birth_location = location:graz
			estate = estate_type:nobles_estate
			adm = 60
			dip = 50
			mil = 80
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
		}
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:nobles }
	}

	option = {
		name = flavor_ser.220.a
		add_army_tradition = army_tradition_severe_bonus
		scope:target_character = {
			move_country = root
			add_character_modifier = { modifier = refuses_to_serve_in_cabinet days = -1 mode = add_and_extend }
		}
	}
}
```