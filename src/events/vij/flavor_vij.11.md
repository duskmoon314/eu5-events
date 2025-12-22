## flavor_vij.11 泰米尔商人权利

**时间范围**：1400.1.1 - 1837.1.1，每月 2% 概率触发

**触发条件**：
- 国家文化不是泰米尔文化，但国内存在泰米尔文化人口。
- 在 `tamil_land_area` 地区，至少有 2 个城市地点的本地控制度大于 50%。

**关键效果**：
- **选项 A (flavor_vij.11.a)**：
  - 解锁并授予特权 `vij_tamil_trading_rights`。
  - 在 `tamil_land_area` 地区内，所有由本国拥有、且文化为泰米尔的市民阶层人口，获得激进满意度加成。
  - 贵族阶层获得轻度满意度惩罚。

- **选项 B (flavor_vij.11.b)**：
  - 在 `tamil_land_area` 地区内，所有由本国拥有、且文化为泰米尔的市民阶层人口，获得激进满意度惩罚。
  - 国家获得轻度稳定度加成。
  - 贵族阶层获得极端满意度加成。

**背景介绍**：
作为南印度的重要政权，毗奢耶那伽罗帝国统治着包含大量泰米尔人口的地区。泰米尔商人阶层在帝国内外贸易网络中扮演着关键角色。此事件反映了帝国中央政权在面对境内重要的非主流文化商业群体时，需要在安抚该群体以维持经济活力与迎合本土贵族政治压力之间做出抉择。授予贸易特权可能激化与本土贵族的矛盾，而压制泰米尔商人则可能损害商业税收并引发不满。

**完整事件代码**：
```pdx
flavor_vij.11 = {
	type = country_event
	title = flavor_vij.11.title
	desc = flavor_vij.11.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VIJ
		from = 1400.1.1
		to = 1837.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		"culture_percentage_in_country(culture:tamil)" > 0
		NOT = { culture = culture:tamil }
		area:tamil_land_area = {
			any_location_in_area = {
				count >= 2
				is_city = yes
				local_control > 0.50
			}
		}
	}

	option = {
		name = flavor_vij.11.a
		unlock_estate_privilege_effect = { type = vij_tamil_trading_rights }
		grant_estate_privilege = estate_privilege:vij_tamil_trading_rights
		area:tamil_land_area = {
			every_location_in_area = {
				limit = { owner = root }
				every_pop = {
					limit = {
						owner = root
						culture = culture:tamil
						pop_type = pop_type:burghers
					}
					add_pop_satisfaction = pop_satisfaction_radical_bonus
				}
			}
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
	option = {
		name = flavor_vij.11.b
		area:tamil_land_area = {
			every_location_in_area = {
				limit = { owner = root }
				every_pop = {
					limit = {
						owner = root
						culture = culture:tamil
						pop_type = pop_type:burghers
					}
					add_pop_satisfaction = pop_satisfaction_radical_penalty
				}
			}
		}
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_bonus }
	}
}
```