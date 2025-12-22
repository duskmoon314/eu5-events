## flavor_ser.31 新帝国的黎明

**时间范围**：1337.1.1 - 1453.6.1（每月 20% 概率触发）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 角色 `ser_stefan_dusan` 存活且为国家统治者（`is_alive = yes` 且 `is_ruler = yes`）。
- 完全拥有以下所有省份：
  - `chalkidiki_province`
  - `central_macedonia_province`
  - `upper_macedonia_province`
  - `lower_macedonia_province`
  - `thessaly_province`

**关键效果**：
- **选项 A：`flavor_ser.31.a`**
  - 将国家等级提升为帝国（`set_country_rank = country_rank:rank_empire`）。
  - 在首都引发“宣称帝国”的敌对情绪（`drop_antagonism_bomb`）。
  - 获得巨额威望（`add_prestige = prestige_extreme_bonus`）。
  - **若国家宗教为正教（`religion = religion:orthodox`）**：
    - 退出所有已有的自治牧首区国际组织。
    - 创建一个新的自治牧首区国际组织，并成为其领导者。
    - 在选定位置（优先为 `peja` 地区，否则为首都）创建一个重要度为 2 的“主教座堂”圣地（`episcopal_see`）。
    - 在新创建的自治牧首区中设置变量 `seat` 为该圣地位置。
    - 在首都引发“创建分裂自治牧首区”的敌对情绪。
- **选项 B：`flavor_ser.31.b`**
  - 获得巨额威望（`add_prestige = prestige_extreme_bonus`）。
  - 增加 25 点宗教影响力（`add_religious_influence_if_valid = 25`）。

**背景介绍**：
该事件模拟了14世纪塞尔维亚帝国在斯特凡·杜尚统治下的崛起。在成功控制马其顿和色萨利等关键地区后，塞尔维亚王国具备了建立帝国、挑战区域霸权的基础。事件的核心抉择在于是否立即宣布成立帝国并建立独立的塞尔维亚正教会（自治牧首区），这既是政治野心的体现，也可能引发周边强权（尤其是拜占庭帝国）的强烈反应。另一个选项则更为谨慎，专注于巩固国内权威和宗教影响力。

**完整事件代码**：
```pdx
flavor_ser.31 = { #The Dawn of a New Empire
	hide_portraits = yes
	type = country_event
	title = flavor_ser.31.title
	desc = flavor_ser.31.desc
	historical_info = flavor_ser.31.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SER
		from = 1337.1.1
		to = 1453.6.1
		monthly_chance = 20
	}

	trigger = {
		at_war = no
		character:ser_stefan_dusan = {
			is_alive = yes
			is_ruler = yes
		}
		own_entire_province = province_definition:chalkidiki_province
		own_entire_province = province_definition:central_macedonia_province
		own_entire_province = province_definition:upper_macedonia_province
		own_entire_province = province_definition:lower_macedonia_province
		own_entire_province = province_definition:thessaly_province
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:nobles background = pop_type:soldiers }
		if = {
			limit = {
				owns = location:peja
			}
			location:peja = {
				save_scope_as = selected_location
			}
		}
		else = {
			capital = {
				save_scope_as = selected_location
			}
		}
		ruler_or_regent ?= { save_scope_as = target_character }
	}

	#This is our moment of glory!
	option = {
		name = flavor_ser.31.a

		set_country_rank = country_rank:rank_empire
		drop_antagonism_bomb = {
			target = capital
			modifier = antagonism_claimed_empire
		}
		add_prestige = prestige_extreme_bonus
		if = {
			limit = { religion = religion:orthodox }
			if = {
				limit = {
					any_international_organizations_member_of = {
						international_organization_type = international_organization_type:autocephalous_patriarchate
					}
				}
				every_international_organizations_member_of = {
					limit = {
						international_organization_type = international_organization_type:autocephalous_patriarchate
					}
					remove_country_from_international_organization = root
				}
			}
			create_international_organization = {
				type = international_organization_type:autocephalous_patriarchate
				custom_tooltip = {
					text = new_autocephalous_patriarchate.tt
					add_country_to_international_organization = prev
					set_leader_country = prev
				}
			}
			religion:orthodox = {
				create_holy_site = {
					name = episcopal_see
					type = episcopal_see
					importance = 2
					location = scope:selected_location
					religions = { religion:orthodox }
				}
			}
			autocephalous_patriarchate = {
				set_variable = {
					name = seat
					value = scope:selected_location
				}
			}
			drop_antagonism_bomb = {
				target = capital
				modifier = antagonism_created_splinter_autocephalous_patriarchate
			}
		}
	}

	#Make haste, slowly...
	option = {
		name = flavor_ser.31.b

		add_prestige = prestige_extreme_bonus
		add_religious_influence_if_valid = {
			VALUE = 25
		}
	}
}
```