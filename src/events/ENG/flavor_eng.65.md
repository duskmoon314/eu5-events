## flavor_eng.65 康沃尔与德文郡锡矿法

### 时间范围
**1201.1.1 - 1748.1.1**，每月有 **1%** 的概率触发。

### 触发条件
- 完全拥有省份 `devon_province`（德文郡）。
- 完全拥有省份 `cornwall_province`（康沃尔郡）。

### 关键效果
**选项 A：`flavor_eng.65.a`（历史选项）**
- 设置变量 `stannary_law = 1`。
- 在 `cornwall_province` 省份的所有地块上，施加 `control_mild_penalty`（轻度控制惩罚）。
- 在 `devon_province` 省份的所有地块上，施加 `control_mild_penalty`（轻度控制惩罚）。

**选项 B：`flavor_eng.65.b`**
- **触发前提**：当前统治者拥有特质 `charismatic_negotiator`（魅力谈判家）。
- 在 `cornwall_province` 或 `devon_province` 省份所有拥有的地块上，施加 `control_severe_penalty`（重度控制惩罚）。

**选项 C：`flavor_eng.65.c`**
- 在 `cornwall_province` 或 `devon_province` 省份所有拥有的地块上，为所有属于本国、类型为 `pop_type:peasants`（农民阶层）的人口，施加 `pop_satisfaction_extreme_penalty`（人口满意度极端惩罚）。

### 背景介绍
该事件涉及英格兰西南部康沃尔和德文郡历史悠久的锡矿开采业。自中世纪起，该地区就以锡矿闻名，并发展出一套独特的法律和管理体系——“锡矿法”（Stannary Law），用以规范采矿活动、税收和矿工权利。事件反映了王室或政府试图介入、管理这一重要经济资源时可能面临的选择：是沿用传统法律维持稳定但控制力稍弱，还是强力介入以加强控制但可能引发不满，或是完全忽视当地利益导致民众反抗。

### 完整事件代码
```pdx
flavor_eng.65 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.65.title
	desc = flavor_eng.65.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1201.1.1
		to = 1748.1.1
		monthly_chance = 1
	}

	trigger = {
		own_entire_province = province_definition:devon_province
		own_entire_province = province_definition:cornwall_province
	}

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		character:eng_john_lackland = { save_scope_as = john_lackland }

		province_definition:devon_province = {
			save_scope_as = devon
		}

		province_definition:cornwall_province = {
			save_scope_as = cornwall
		}

		province_definition:cornwall_province = {
			random_location_in_province_definition = {
				save_scope_as = target_location
			}
		}

	}

	option = {
		name = flavor_eng.65.a
		historical_option = yes

		set_variable = { name = stannary_law value = 1 }

		province_definition:cornwall_province = {
			every_location_in_province_definition = {
				change_control = control_mild_penalty
			}
		}

		province_definition:devon_province = {
			every_location_in_province_definition = {
				change_control = control_mild_penalty
			}
		}

	}

	option = {
		name = flavor_eng.65.b
		trigger = { ruler = { has_trait = charismatic_negotiator } }

		every_owned_location = {
			limit = {
				OR = {
					province_definition = province_definition:cornwall_province
					province_definition = province_definition:devon_province
				}
			}
			change_control = control_severe_penalty
		}

	}

	option = {
		name = flavor_eng.65.c

		every_owned_location = {
			limit = {
				OR = {
					province_definition = province_definition:cornwall_province
					province_definition = province_definition:devon_province
				}

			}
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:peasants
				}
				add_pop_satisfaction = pop_satisfaction_extreme_penalty
			}
		}

	}

	historical_info = flavor_eng.65.historical_info

}
```