## flavor_ira.22 部落与突厥文化

**时间范围**：1337.1.1 - 1600.1.1（每月 5% 概率触发）

**触发条件**：
- 国家拥有部落阶层（`estate_type:tribes_estate`）。
- 国家人口中，突厥文化组（`culture_group:turkic_group`）的占比大于0。

**关键效果**：
- **选项 A** (`flavor_ira.22.a`)：
  - 增加3点年度人力。
  - 部落阶层满意度获得小幅提升（`estate_satisfaction_mild_bonus`）。
  - （自定义提示文本）在所有由突厥文化组主导的省份，控制力下降（`control_weak_penalty`）。
- **选项 B** (`flavor_ira.22.b`)：
  - 增加2点年度人力。
  - 部落阶层满意度受到轻微惩罚（`estate_satisfaction_weak_penalty`）。

**背景介绍**：
在1337年至1600年间，作为拥有部落阶层和突厥文化人口的国家，统治者面临着如何整合与管理这些传统势力的挑战。事件反映了国家在利用部落人力与维持地方控制之间的权衡。选项A试图通过大幅提升部落满意度来获取更多人力支持，但可能以牺牲部分突厥文化地区的直接控制力为代价；选项B则采取更为谨慎的策略，在获取较少人力增量的同时，避免过度激化与部落的关系。

**完整事件代码**：
```pdx
flavor_ira.22 = {
	type = country_event
	title = flavor_ira.22.title
	desc = flavor_ira.22.desc

	dynamic_historical_event = {
		tag = IRA
		from = 1337.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	fire_only_once = yes
	
	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	trigger = {
		country_has_estate = estate_type:tribes_estate
		culture_group_percentage_in_country = {
			culture_group = culture_group:turkic_group
			value > 0
		}
	}

	option = {
		name = flavor_ira.22.a
		add_yearly_manpower = 3
		add_estate_satisfaction = { type = estate_type:tribes_estate value = estate_satisfaction_mild_bonus }
		custom_tooltip = {
			text = flavor_ira.22.a.tt
			every_owned_location = {
				limit = {
					dominant_culture = { has_culture_group = culture_group:turkic_group }
				}
				change_control = control_weak_penalty
			}
		}
	}
	option = {
		name = flavor_ira.22.b
		add_yearly_manpower = 2
		add_estate_satisfaction = { type = estate_type:tribes_estate value = estate_satisfaction_weak_penalty }
	}
}
```