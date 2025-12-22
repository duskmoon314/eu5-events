## flavor_eng.179 印刷厂与审查

**时间范围**：1631.1.1 - 1661.1.1（每月 1% 概率触发）

**触发条件**：
- 事件仅对英格兰（`ENG`）或大不列颠（`GBR`）国家触发。
- 在大不列颠地区（`region:great_britain_region`）内，至少有一个省份同时满足以下条件：
  - 该省份的所有者为触发事件的国家。
  - 该省份拥有至少1级的印刷厂建筑（`printing_press_shop`）。

**关键效果**：
- **选项 A (flavor_eng.179.a)**：
  - 社会价值观变化：`traditionalist_vs_innovative` 向“传统主义”方向移动（`societal_value_move_to_left`）。
  - 获得少量金钱（`change_gold_effect = { scale = 1 }`）。

- **选项 B (flavor_eng.179.b)**：
  - 社会价值观变化：`spiritualist_vs_humanist` 向“人文主义”方向移动（`societal_value_move_to_right`）。
  - **如果**国家政策中包含“严格审查”（`strict_censorship`）：
    - 教士阶层（`clergy_estate`）满意度遭受严重惩罚（`estate_satisfaction_severe_penalty`）。
    - 显示自定义提示 `flavor_eng.179.tt1`。
  - 在大不列颠地区内随机一个满足触发条件的省份（被标记为 `target_location`）中：
    - 摧毁该省份的印刷厂建筑（`destroy_building`）。
    - 该省份所有属于触发国且为教士阶层（`pop_type:clergy`）的人口，其满意度遭受终极惩罚（`pop_satisfaction_ultimate_penalty`）。
  - 显示自定义提示 `flavor_eng.179.tt2`。

**背景介绍**：
此事件模拟了17世纪中叶英格兰（或大不列颠）印刷术普及后可能引发的社会与宗教冲突。印刷厂作为新兴的信息传播工具，一方面可能推动思想解放与人文主义（选项B），另一方面也可能因其传播的内容挑战传统权威和宗教教义，引发保守势力的反弹（选项A）。事件中的审查与破坏印刷厂选项，反映了当时宗教与世俗权力对信息控制的紧张关系。

**完整事件代码**：
```pdx
flavor_eng.179 = {

	type = country_event
	title = flavor_eng.179.title
	desc = flavor_eng.179.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1631.1.1
		to = 1661.1.1
		monthly_chance = 1
	}

	trigger = {

		region:great_britain_region = {
			any_location_in_region = {
				owner ?= root
				has_building_with_at_least_one_level = printing_press_shop
			}
		}

	}

	illustration_tags = {
		10 = angry
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		region:great_britain_region = {
			random_location_in_region = {
				limit = {
					owner ?= root
					has_building_with_at_least_one_level = printing_press_shop
				}
				save_scope_as = target_location
			}
		}

	}

	option = {
		name = flavor_eng.179.a

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}

		change_gold_effect = { scale = 1 }

	}

	option = {
		name = flavor_eng.179.b

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_right
		}

		if = {
			limit = { has_policy = strict_censorship }
			add_estate_satisfaction = { type = estate_type:clergy_estate
				value = estate_satisfaction_severe_penalty
			}
			custom_tooltip = flavor_eng.179.tt1
		}

		scope:target_location = {
			destroy_building = "building(building_type:printing_press_shop|owner)"
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:clergy
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_penalty
			}
		}

		custom_tooltip = flavor_eng.179.tt2

	}

	historical_info = flavor_eng.179.historical_info

}
```