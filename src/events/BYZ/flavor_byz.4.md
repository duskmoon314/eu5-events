## flavor_byz.4 安条克整合

**时间范围**：1300.1.1 - 1800.1.1（每月 10% 概率）

**触发条件**：
- 国家宗教为东正教（`religion = religion:orthodox`）。
- 拥有并正在整合安条克省份（`own_entire_province = province_definition:antakya_province` 且 `is_integrating = province_definition:antakya_province`）。

**关键效果**：
- **选项**：`flavor_byz.4.a`
  - 获得少量威望（`add_prestige = prestige_mild_bonus`）。
  - 在安条克省份（`province_definition:antakya_province`）中，所有由事件触发国拥有的地块，其整合进度增加50点（`change_integration_progress = 50`）。

**背景介绍**：
当拜占庭帝国收复并致力于整合安条克这一重要的历史与宗教中心时，东正教会在当地的影响力与整合工作取得了显著进展。此事件反映了帝国在恢复旧疆域、强化核心地区控制过程中，宗教力量所发挥的稳定与促进作用。

**完整事件代码**：
```pdx
flavor_byz.4 = {
	type = country_event
	title = flavor_byz.4.title
	desc = flavor_byz.4.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BYZ
		from = 1300.1.1
		to = 1800.1.1
		monthly_chance = 10
	}
		
	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		religion = religion:orthodox
		own_entire_province = province_definition:antakya_province
		is_integrating = province_definition:antakya_province
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_byz.4.a

		add_prestige = prestige_mild_bonus
		province_definition:antakya_province = {
			every_location_in_province_definition = {
				limit = {
					owner = root
				}
				change_integration_progress = 50
			}
		}
	}
}
```