## flavor_hsa.3 议会中的优先事项

**时间范围**：无特定时间范围（无 `from` 和 `to` 字段），事件在满足触发条件后持续有效。

**触发概率**：无 `monthly_chance` 字段，事件由触发条件决定。

**触发条件**：
- 国家标签为 `HSA`。
- 国家拥有议会（`has_parliament = yes`）。

**关键效果**：
事件提供四个选项，每个选项会为国家统治者或摄政（`target_character`）添加一个持续1年的修正器（`years = -1`），并替换（`mode = replace`）已有的同类修正。

- **选项 A (flavor_hsa.3.a)**：
  - **触发条件**：国家拥有贵族阶层（`estate_type:nobles_estate`），且贵族阶层可以参与议会（`modifier:nobles_estate_can_participate_in_parliament = yes`）。
  - **效果**：为目标人物添加修正器 `matters_of_the_nobles_modifier`。

- **选项 B (flavor_hsa.3.b)**：
  - **触发条件**：国家拥有市民阶层（`estate_type:burghers_estate`），且市民阶层可以参与议会（`modifier:burghers_estate_can_participate_in_parliament = yes`）。
  - **效果**：为目标人物添加修正器 `matters_of_the_burghers_modifier`。

- **选项 C (flavor_hsa.3.c)**：
  - **触发条件**：国家拥有农民阶层（`estate_type:peasants_estate`），且农民阶层可以参与议会（`modifier:peasants_estate_can_participate_in_parliament = yes`）。
  - **效果**：为目标人物添加修正器 `matters_of_the_peasants_modifier`。

- **选项 D (flavor_hsa.3.d)**：
  - **触发条件**：无额外条件。
  - **效果**：为目标人物添加修正器 `matters_of_the_crown_modifier`。

**背景介绍**：
此事件模拟了HSA国家在议会政治中，统治者或摄政需要面对并优先处理不同社会阶层诉求的决策场景。当国家拥有议会时，君主必须权衡贵族、市民、农民等阶层的利益，或者选择专注于巩固王权本身。每个选择都代表了未来一年内国家政策的主要倾斜方向。

**代码块**：
```pdx
flavor_hsa.3 = {
	hide_portraits = yes
	type = country_event
	title = flavor_hsa.3.title
	desc = flavor_hsa.3.desc
	trigger = {
		tag = HSA
		has_parliament = yes
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler_or_regent ?= { save_scope_as = target_character }
	}

	option = {
		name = flavor_hsa.3.a

		trigger = {
			country_has_estate = estate_type:nobles_estate
			modifier:nobles_estate_can_participate_in_parliament = yes
		}
		scope:target_character = {
			add_character_modifier = {
				modifier = matters_of_the_nobles_modifier
				years = -1
				mode = replace
			}
		}

	}
	option = {
		name = flavor_hsa.3.b

		trigger = {
			country_has_estate = estate_type:burghers_estate
			modifier:burghers_estate_can_participate_in_parliament = yes
		}

		scope:target_character = {
			add_character_modifier = {
				modifier = matters_of_the_burghers_modifier
				years = -1
				mode = replace
			}
		}

	}
	option = {
		name = flavor_hsa.3.c

		trigger = {
			country_has_estate = estate_type:peasants_estate
			modifier:peasants_estate_can_participate_in_parliament = yes
		}

		scope:target_character = {
			add_character_modifier = {
				modifier = matters_of_the_peasants_modifier
				years = -1
				mode = replace
			}
		}

	}

	option = {
		name = flavor_hsa.3.d


		scope:target_character = {
			add_character_modifier = {
				modifier = matters_of_the_crown_modifier
				years = -1
				mode = replace
			}
		}

	}
}
```