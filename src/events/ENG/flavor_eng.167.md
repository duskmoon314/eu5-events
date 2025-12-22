## flavor_eng.167 亨利·哈德逊的探险

**时间范围**：1590.1.1 - 1620.1.1 （每月 5% 概率）

**触发条件**：
- 拥有至少一个附庸国，且该附庸国满足以下任一条件：
  - 是贸易公司，且其首府位于阿尔汉格尔斯克地区。
  - 是贸易公司或殖民领，且其首府位于东海岸地区。
- 玩家（事件触发国）尚未探索哈德逊湾海域的任何地点。

**关键效果**：
- **选项 A**：
  - 花费 6 个月收入。
  - 有 25% 概率获得少量威望，并探索哈德逊湾海域。
  - 有 75% 概率（隐藏效果）导致创建的亨利·哈德逊角色死亡，但仍会探索哈德逊湾海域。
  - 显示自定义提示 `flavor_eng.167.tt1`、`flavor_eng.167.tt2` 和 `flavor_eng.167.tt3`。
- **选项 B**：
  - 损失少量威望。
  - 显示自定义提示 `flavor_eng.167.tt4`。

**背景介绍**：
该事件模拟了英国探险家亨利·哈德逊在16世纪末至17世纪初寻找西北航道的历史。当时，英国正通过其贸易公司和殖民地在北美东海岸及俄罗斯北部（阿尔汉格尔斯克）扩张商业利益。哈德逊受雇于英国，旨在探索一条通往亚洲的北方航线，其探险最终导致了哈德逊湾的发现，但也因其船员的叛变而悲剧收场。此事件反映了地理大发现时代欧洲列强对未知海域的探索与冒险。

**完整事件代码**：
```pdx
flavor_eng.167 = {
	type = country_event
	title = flavor_eng.167.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					OR = {
						any_subject = {
							is_subject_type = trade_company
							capital.region = location:arkhangelsk.region
						}
						any_subject = {
							is_subject_type = trade_company
							capital.region = region:east_coast_region
						}
					}
				}
				desc = flavor_eng.167.desc_trade_company
			}
			triggered_desc = {
				trigger = {
					any_subject = {
						is_subject_type = colonial_nation
						capital.region = region:east_coast_region
					}
				}
				desc = flavor_eng.167.desc_colonial_nation
			}
		}
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1590.1.1
		to = 1620.1.1
		monthly_chance = 5
	}

	trigger = {

		OR = {
			any_subject = {
				is_subject_type = trade_company
				capital.region = location:arkhangelsk.region
			}
			any_subject = {
				OR = {
					is_subject_type = trade_company
					is_subject_type = colonial_nation
				}
				capital.region = region:east_coast_region
			}
		}

		NOT = {
			area:hudson_bay_sea_zones_area = {
				any_location_in_area = {
					is_discovered_by = root
				}
			}
		}

	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }

		random_subject = {
			limit = {
				is_subject_type = colonial_nation
				capital.region = region:east_coast_region
			}
			save_scope_as = target_colony
		}

		area:hudson_bay_sea_zones_area = {
			random_location_in_area = {
				save_scope_as = target_location
			}
		}

		create_character = {
			first_name = name_henry
			last_name = Hudson
			adm = 25
			dip = 25
			mil = 50
			birth_date = 1565.1.1
			birth_location = location:london
			estate = estate_type:burghers_estate
			add_trait = trait:navigator
			religion = root.religion
			save_scope_as = henry_hudson
			script = eng_henry_hudson
		}

	}

	option = {
		name = flavor_eng.167.a

		change_gold_effect = { scale = -6 }

		random_list = {
			25 = {
				add_prestige = prestige_mild_bonus
				discover_area = area:hudson_bay_sea_zones_area
			}
			75 = {
				hidden_effect = { kill_character_silently = scope:henry_hudson }
				discover_area = area:hudson_bay_sea_zones_area
				custom_tooltip = flavor_eng.167.tt1
			}
		}

		custom_tooltip = flavor_eng.167.tt2
		custom_tooltip = flavor_eng.167.tt3

	}

	option = {
		name = flavor_eng.167.b

		add_prestige = prestige_mild_penalty

		custom_tooltip = flavor_eng.167.tt4

	}

}
```