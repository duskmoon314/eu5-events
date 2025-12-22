## [flavor_cas.1202] 美利奴羊毛的声誉

**时间范围**：1500.1.1 - 1600.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有变量 `mesta_expanded`。
- 国家当前拥有统治者。

**关键效果**：
- **选项 A (历史选项)**：
  - 为伊比利亚地区所有出产 `goods:wool`（羊毛）的省份添加持续50年的修正 `quality_merino_wool`（美利奴羊毛品质）。
  - 增加 `estate_type:nobles_estate`（贵族阶层）和 `estate_type:clergy_estate`（教士阶层）的阶层满意度 `estate_satisfaction_mild_bonus`。

- **选项 B**：
  - 增加 `estate_type:burghers_estate`（市民阶层）的阶层满意度 `estate_satisfaction_mild_bonus`。
  - 设置变量 `spanish_cloth_industry` 的值为 1。

**背景介绍**：
在16世纪，西班牙的美利奴羊毛以其卓越的品质享誉欧洲。这一事件反映了当时西班牙王室通过“梅斯塔”（Mesta）牧羊主行会，对优质羊毛生产与贸易进行管理和推广的历史。选择支持传统的羊毛出口（选项A）将巩固贵族和教士阶层的利益，而选择发展本土纺织业（选项B）则会促进市民阶层的壮大。

**完整事件代码**：
```plaintext
flavor_cas.1202 = { #Reputation of Merino Wool
	hide_portraits = yes
	type = country_event
	title = flavor_cas.1202.title
	desc = flavor_cas.1202.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:peasants background = pop_type:peasants }
		ruler = {
			save_scope_as = target_character
		}
	}

	trigger = {
		has_variable = mesta_expanded
		has_ruler = yes
	}

	option = {
		name = flavor_cas.1202.a

		historical_option = yes
		custom_tooltip = flavor_cas.1202.a.tt
		hidden_effect = {
			every_owned_location = {
				limit = {
					raw_material = goods:wool
					region = region:iberia_region
				}
				add_location_modifier = {
					modifier = quality_merino_wool
					years = 50
					mode = add_and_extend
				}
			}
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}

	option = {
		name = flavor_cas.1202.b

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		custom_tooltip = flavor_cas.1202.b.tt
		set_variable = { name = spanish_cloth_industry value = 1 }
	}
}
```