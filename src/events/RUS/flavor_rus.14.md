## flavor_rus.14 尼基塔·米宁（尼康）登场

**时间范围**：1635.1.1 - 1685.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教为东正教。
- 国家是“自主牧首区”类型国际组织的成员。
- 该“自主牧首区”组织的席位由本国拥有。
- 在“北希腊”地区，至少存在一个省份，其所有者满足以下条件：
  - 是“自主牧首区”类型国际组织的成员。
  - 该“自主牧首区”组织的席位位于君士坦丁堡。

**关键效果**：
- **选项 A (历史选项)**：
  - 获得“温和的宗教影响力加成”。
  - 社会价值观“传统主义 vs 创新”向“右”（传统主义）方向移动。
  - 人物“尼基塔·米宁（尼康）”加入本国。
  - 显示自定义提示 `flavor_rus.14.tt2`。
- **选项 B**：
  - 获得“温和的稳定度加成”。
  - 社会价值观“传统主义 vs 创新”向“左”（创新）方向移动。
  - 人物“尼基塔·米宁（尼康）”加入本国，并为其添加一个持续1年的“拒绝在内阁任职”角色修正。

**背景介绍**：
此事件模拟了17世纪俄罗斯东正教会内部的重要历史时刻。尼康（原名尼基塔·米宁）是一位极具影响力的牧首，他的改革引发了俄罗斯东正教会的深刻分裂（旧礼仪派分裂）。事件发生的时间窗口（1635-1685年）覆盖了尼康从崭露头角到担任莫斯科牧首并进行重大改革的时期。触发条件反映了当时俄罗斯东正教会与以君士坦丁堡为中心的普世牧首区之间复杂的关系，以及俄罗斯寻求确立自身在东正教世界领导地位的背景。

**完整事件代码**：
```plaintext
flavor_rus.14 = {
	type = country_event
	title = flavor_rus.14.title
	desc = flavor_rus.14.desc
	image = "gfx/interface/illustrations/international_organization_types/autocephalous_patriarchate.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1635.1.1
		to = 1685.1.1
		monthly_chance = 5
	}

	trigger = {

		religion = religion:orthodox

		is_member_of_international_organization_of_type = {
			type = autocephalous_patriarchate
		}

		autocephalous_patriarchate = {
			var:seat = {
				owner = root
			}
		}

		area:northern_greece_area = {
			any_location_in_area = {
				owner = {
					is_member_of_international_organization_of_type = {
						type = autocephalous_patriarchate
					}
					autocephalous_patriarchate = {
						var:seat = location:constantinople
					}
				}
			}
		}

	}

	immediate = {
		create_character = {
			first_name = name_nicetas
			last_name = Minin
			nickname = Nikon
			adm = 81
			dip = 36
			mil = 39
			estate = estate_type:clergy_estate
			birth_location = location:nizhny_novgorod
			save_scope_as = nikita_minin
			script = rus_nikita_minin
			create_in_limbo = yes
		}

		capital = {
			save_scope_as = target_location
		}
	}


	option = {
		name = flavor_rus.14.a
		historical_option = yes

		add_religious_influence = religious_influence_mild_bonus

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}

		scope:nikita_minin = { move_country = root }
		custom_tooltip = flavor_rus.14.tt2
	}

	option = {
		name = flavor_rus.14.b

		add_stability = stability_mild_bonus

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}

		scope:nikita_minin = {
			move_country = root
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}
	}

	historical_info = flavor_rus.14.historical_info

}
```