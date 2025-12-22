## flavor_usa.3 西北土地法令

**时间范围**  
无明确 `from` 与 `to` 日期，事件仅在满足触发条件时发生一次。

**触发条件**  
- 国家处于活跃的 `situation:colonial_revolution`（殖民革命局势）中。
- 国家主流文化属于 `culture_group:british_group`（不列颠文化组）。
- 国家不是附庸国。
- 国家首都存在，且位于 `region:east_coast_region`（东海岸地区）。
- 国家在以下所有地区拥有存在度：
  - `area:ohio_area`（俄亥俄地区）
  - `area:michigan_area`（密歇根地区）
  - `area:illinois_area`（伊利诺伊地区）
  - `area:wisconsin_area`（威斯康星地区）
  - `area:superior_area`（苏必利尔地区）

**关键效果**  
- **选项 A** (`flavor_usa.3.a`)：
  - 对本国拥有的、位于上述五个地区（俄亥俄、密歇根、伊利诺伊、威斯康星、苏必利尔）的每一个地点：
    - 增加 `development_weak_bonus`（微弱发展度增益）。
    - 减少 `control_mild_penalty`（轻度控制力惩罚）。

- **选项 B** (`flavor_usa.3.b`)：
  - 对本国拥有的、位于上述五个地区（俄亥俄、密歇根、伊利诺伊、威斯康星、苏必利尔）的每一个地点：
    - 减少 `development_weak_penalty`（微弱发展度惩罚）。
    - 增加 `control_mild_bonus`（轻度控制力增益）。

**背景介绍**  
该事件模拟了美国独立战争时期及战后，新生的美利坚合众国如何处理阿巴拉契亚山脉以西、五大湖以南的广阔“西北领地”。这片土地原由英国控制，随着革命进程，其所有权、定居开发与行政管理成为邦联政府面临的关键问题。事件反映了国家在资源开发（发展度）与边疆管控（控制力）之间的政策权衡。

**完整事件代码**
```pdx
flavor_usa.3 = {
	type = country_event
	title = flavor_usa.3.title
	desc = flavor_usa.3.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		is_situation_active = situation:colonial_revolution
		culture = {
			has_culture_group = culture_group:british_group
		}
		is_subject = no
		exists = capital
		capital.region = region:east_coast_region

		has_presence_in = area:ohio_area
		has_presence_in = area:michigan_area
		has_presence_in = area:illinois_area
		has_presence_in = area:wisconsin_area
		has_presence_in = area:superior_area
	}

	option = {
		name = flavor_usa.3.a

		custom_tooltip = {
			text = flavor_usa.3.a.tt
			every_owned_location = {
				limit = {
					OR = {
						area = area:ohio_area
						area = area:michigan_area
						area = area:illinois_area
						area = area:wisconsin_area
						area = area:superior_area
					}
				}
				change_development = development_weak_bonus
				change_control = control_mild_penalty
			}
		}
	}
	option = {
		name = flavor_usa.3.b
		
		custom_tooltip = {
			text = flavor_usa.3.b.tt
			every_owned_location = {
				limit = {
					OR = {
						area = area:ohio_area
						area = area:michigan_area
						area = area:illinois_area
						area = area:wisconsin_area
						area = area:superior_area
					}
				}
				change_development = development_weak_penalty
				change_control = control_mild_bonus
			}
		}
	}
}
```