## flavor_csu.100 帕纳卡斯制度推广

**时间范围**  
无明确起止日期（无 `from` 和 `to` 字段），事件在满足触发条件后持续有效。

**触发条件**  
- 国家拥有修正项 `modifier:has_panaqas`（即已启用帕纳卡斯制度）。

**关键效果**  
- **选项：** `flavor_csu.100.a`  
  - 为国内所有尚未拥有 `panaqa_building`（帕纳卡斯建筑）的省份，各建造1级该建筑。

**背景介绍**  
该事件反映了在已建立帕纳卡斯制度的国家中，进一步在全国范围内系统性推广该制度相关基础设施的过程。帕纳卡斯（Panaqas）可能指代某种特定的土地、经济或社会组织体系，事件的执行意味着中央政府致力于将这一制度的具体设施建设到每一个符合条件的地区，以巩固制度在全国的落实与效用。

**完整事件代码**
```plaintext
flavor_csu.100 = {
	type = country_event

	title = flavor_csu.100.title
	desc = flavor_csu.100.desc

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		modifier:has_panaqas = yes
	}
	option = {
		name = flavor_csu.100.a
		custom_tooltip = {
			text = add_panaqas_to_every_location_tt
			every_owned_location = {
				limit = { NOT = { has_building = building_type:panaqa_building } }
				change_building_level_in_location = {
					building = building_type:panaqa_building
					value = 1
				}
			}
		}
	}
}
```