## flavor_ayu.1002 素可泰/阿瑜陀耶问题（回应）

**时间范围**  
无明确 `from` 和 `to` 日期，事件由其他事件触发，无固定时间范围。  
**触发概率**  
无 `monthly_chance` 字段，事件为响应事件，由其他事件触发后立即发生。

**触发条件**  
- 事件为响应事件，无独立 `trigger` 字段。触发条件由调用该事件的前置事件决定。

**关键效果**  
- **选项 A：他们接受了**  
  - 触发条件：当前继承人（`heir`）是目标国家（`scope:target_country`）的统治者（`ruler`）。  
  - 效果：目标国家将继承人设置为新统治者（`set_new_ruler = scope:target_heir`）。  
  - 标注：无 `historical_option = yes` 标记。

- **选项 B：他们拒绝了**  
  - 触发条件：当前继承人（`heir`）不是目标国家（`scope:target_country`）的统治者（`ruler`）。  
  - 效果：目标国家增加严重以上的独立倾向（`add_liberty_desire = liberty_desire_severe_plus`）。  
  - 标注：无 `historical_option = yes` 标记。

**背景介绍**  
该事件是素可泰或阿瑜陀耶地区关于王位继承问题的回应事件。当面临是否接受特定继承人的选择时，接受可能带来统治权的平稳过渡，而拒绝则可能引发附庸或内部势力的强烈不满，增加其独立倾向。事件反映了东南亚历史上王位继承中常见的政治博弈与稳定性挑战。

**完整事件代码**
```plaintext
flavor_ayu.1002 = { #The issue of Sukhothai/Ayutthaya (response)
	type = country_event
	title = flavor_ayu.1002.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = { heir = scope:target_country.ruler }
				desc = flavor_ayu.1002.desc_heir_accepted
			}
			triggered_desc = {
				trigger = { always = yes }
				desc = flavor_ayu.1002.desc_heir_refused
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = { #They accepted
		name = flavor_ayu.1002.a
		trigger = {
			heir = scope:target_country.ruler
		}
		show_as_tooltip = {
			scope:target_country = {
				set_new_ruler = scope:target_heir
			}
		}
	}

	option = { #They refused
		name = flavor_ayu.1002.b
		trigger = {
			NOT = { heir = scope:target_country.ruler }
		}
		show_as_tooltip = {
			scope:target_country = {
				add_liberty_desire = liberty_desire_severe_plus
			}
		}
	}
}
```