## flavor_dlh.7 德里苏丹国的抉择

**时间范围**  
无明确 `from` 和 `to` 日期，事件触发概率未指定（`monthly_chance` 未在代码中定义）。

**触发条件**  
事件为动态历史事件，其触发条件未在代码中直接给出。通常此类事件由游戏引擎在特定历史情境或满足前置条件时自动触发。

**关键效果**  
事件提供两个选项，具体效果如下：

- **选项 A（flavor_dlh.7.a）**  
  **触发条件**：本国拥有变量 `delhi_gave_money` **或** 其宗主国拥有任一附庸国拥有变量 `delhi_gave_territory`。  
  **效果**：
  - 若本国拥有变量 `delhi_gave_money`：
    - 获得金钱，金额为宗主国月贸易与税收收入的 4 倍。
    - 获得大量政府力量（`government_power_extreme_bonus`）。
  - 若本国拥有变量 `delhi_gave_territory`：
    - 显示自定义提示 `gained_delhi_lands_tt`（具体效果未在代码中展开）。
  - 额外获得大量政府力量（`government_power_extreme_bonus`）。

- **选项 B（flavor_dlh.7.b）**  
  **触发条件**：本国既不拥有变量 `delhi_gave_money`，也不拥有变量 `delhi_gave_territory`。  
  **效果**：
  - 其宗主国的所有附庸国中，若首都位于 `bengal_area` 地区：
    - 该附庸国对宗主国的独立倾向大幅增加（`liberty_desire_extreme_plus`）。
    - 该附庸国对宗主国获得负面外交态度修正（`opinion_refused_demands`）。
  - 其宗主国获得国家修正 `silver_famine_modifier`，持续 20 年（模式为叠加与延长）。

**事件后续**  
无论选择哪个选项，事件结束后都将移除变量 `delhi_gave_money` 和 `delhi_gave_territory`。

**背景介绍**  
该事件模拟了德里苏丹国或其相关政权面临的一次重大政治或经济抉择。选项 A 可能代表了接受来自德里（或相关势力）的金钱或领土馈赠，从而巩固自身权力。选项 B 则描绘了拒绝此类提议的后果，可能导致孟加拉地区附庸的不满加剧，以及宗主国陷入长期的“白银饥荒”经济困境。这反映了中世纪印度次大陆上中央政权与地方势力之间复杂的博弈关系。

**完整事件代码**
```pdx
flavor_dlh.7 = {
	type = country_event
	title = flavor_dlh.7.title
	desc = flavor_dlh.7.desc

	illustration_tags = {
		10 = exterior
		10 = armed
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate } 
	}

	option = {
		name = flavor_dlh.7.a 
		trigger = {
			OR = {
				has_variable = delhi_gave_money
				overlord = {
					any_subject = { has_variable = delhi_gave_territory }
				}
			}
		}

		if = {
			limit = { has_variable = delhi_gave_money }
			show_as_tooltip = {
				add_gold = {
					value = overlord.monthly_income_trade_and_tax
					multiply = 4
				}
			}
			add_government_power = government_power_extreme_bonus
		}
		if = {
			limit = { has_variable = delhi_gave_territory }
			custom_tooltip = gained_delhi_lands_tt
		}
		add_government_power = government_power_extreme_bonus
	}

	option = {
		name = flavor_dlh.7.b 

		trigger = {
			NOR = {
				has_variable = delhi_gave_money
				has_variable = delhi_gave_territory
			}
		}

		show_as_tooltip = {
			overlord = {
				every_subject = {
					limit = {
						capital.area = area:bengal_area
					}
					add_liberty_desire = liberty_desire_extreme_plus
					add_opinion = {
						target = overlord
						modifier = opinion_refused_demands
					}
				}
			}
			overlord = {
				add_country_modifier = {
					modifier = silver_famine_modifier
					years = 20
					mode = add_and_extend
				}
			}
		}
	}

	after = {
		remove_variable = delhi_gave_money
		remove_variable = delhi_gave_territory
	}
}
```