## flavor_plc.12 扎乌斯基图书馆

**时间范围**：1750.1.1 - 1821.1.1（每月 10% 概率）

**触发条件**：
- 首都拥有建筑：图书馆

**关键效果**：
- **选项 A** (`flavor_plc.12.a`)：
  - 添加并延长国家修正 `plc_zaluski_library_modifier`，持续20年，规模效果为2.5。
  - 增加神职人员阶层满意度 `estate_satisfaction_mild_bonus`。
  - 每年减少1金币收入。
- **选项 B** (`flavor_plc.12.b`)：
  - 添加并延长国家修正 `plc_zaluski_library_modifier`，持续20年。
  - 每年减少0.25金币收入。
- **选项 C** (`flavor_plc.12.c`)：
  - 增加正统性 `legitimacy_mild_bonus`。
  - 增加贵族阶层满意度 `estate_satisfaction_mild_bonus`。

**背景介绍**：
该事件模拟了波兰立陶宛联邦时期扎乌斯基图书馆的建立与影响。扎乌斯基图书馆是波兰第一座公共图书馆，由约瑟夫·安德烈·扎乌斯基主教于18世纪在华沙建立，旨在收集和保护波兰及欧洲的文化与科学文献。它的建立是波兰启蒙运动的重要标志，体现了当时知识阶层（尤其是神职人员和市民阶层）对教育和文化发展的推动，同时也反映了国家在财政支持与文化投入之间的权衡。

**完整事件代码**：
```plaintext
flavor_plc.12 = {
	type = country_event
	title = flavor_plc.12.title
	desc = flavor_plc.12.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = PLC
		from = 1750.1.1
		to = 1821.1.1
		monthly_chance = 10
	}

	trigger = {
		capital = {
			has_building = building_type:library
		}
	}

	illustration_tags = {
		10 = interior
		10 = happy
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:clergy_estate }
		capital = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_plc.12.a

		add_country_modifier = {
			mode = add_and_extend
			modifier = plc_zaluski_library_modifier
			size = {
				value = 2.5
			}
			years = 20
		}

		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}

		add_yearly_gold = -1
	}

	option = {
		name = flavor_plc.12.b

		add_country_modifier = {
			mode = add_and_extend
			modifier = plc_zaluski_library_modifier
			years = 20
		}

		add_yearly_gold = -0.25
	}

	option = {
		name = flavor_plc.12.c


		add_legitimacy = legitimacy_mild_bonus

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}
}
```