## [flavor_tim_governor.7] 帖木儿总督事件

**时间范围**  
无特定时间范围（无 `from` 和 `to` 字段），事件触发概率为每月基础概率（`monthly_chance` 未在代码中指定，通常为默认值）。

**触发条件**  
- 国家拥有统治者（`has_ruler = yes`）。
- 国家已实施政府改革“索尤尔加尔总督制”（`has_reform = government_reform:soyurghal_governor_reform`）。

**关键效果**  
- **选项 A（`flavor_tim_governor.7.a`）**  
  降低首都所在区域（`target_area`）中所有本国拥有的省份的发展度（`change_development = development_weak_penalty`）。  
  *（无 `historical_option = yes` 标记）*

- **选项 B（`flavor_tim_governor.7.b`）**  
  减少国家金钱（`change_gold_effect = { scale = -0.5 }`）。  
  降低国家稳定度（`add_stability = stability_mild_penalty`）。  
  *（无 `historical_option = yes` 标记）*

**背景介绍**  
该事件模拟了帖木儿帝国（或采用类似总督制度的国家）在实施“索尤尔加尔”总督制时可能面临的治理挑战。总督在地方管理中可能因过度征税或管理不善，导致首都区域经济衰退或国家财政与稳定受损，统治者需在维持地方控制与避免国内动荡之间做出抉择。

**完整事件代码**  
```pdx
flavor_tim_governor.7 = {
	type = country_event
	title = flavor_tim_governor.7.title
	desc = flavor_tim_governor.7.desc

	trigger = {
		has_ruler = yes
		has_reform = government_reform:soyurghal_governor_reform
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
		capital.area = {
			save_scope_as = target_area
		}

		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tim_governor.7.a

		custom_tooltip = {
			text = timurid_governor_decrease_development_in_area_tt
			scope:target_area = {
				every_location_in_area = {
					limit = {
						owner ?= root
					}
					change_development = development_weak_penalty
				}
			}
		}
	}

	option = {
		name = flavor_tim_governor.7.b

		change_gold_effect = { scale = -0.5 }

		add_stability = stability_mild_penalty
	}
}
```