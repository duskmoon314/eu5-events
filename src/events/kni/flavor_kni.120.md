## [flavor_kni.120] 罗德岛资源开发

**时间范围：** 1340.1.1 - 1405.1.1 (每月 5% 概率)

**触发条件：**
- 国家标签为 `KNI` (医院骑士团)。
- 拥有罗德岛 (`location:rodos`)。

**关键效果：**

**选项 A (`flavor_kni.120.a`):**
- **若** 国家拥有变量 `kni_receive_events_about_building_capital_variable`：
    - 目标地点（罗德岛）发展度获得 `development_weak_penalty`。
    - 目标地点随机一个属于本国、类型为 `pop_type:burghers` (市民阶层) 的人口：
        - 人口规模增加 `0.25`。
        - 人口满意度获得 `pop_satisfaction_severe_bonus`。
    - 显示自定义提示 `because_we_opted_inwards_tt`。
- **否则**：
    - 目标地点（罗德岛）发展度获得 `development_weak_penalty`。

**选项 B (`flavor_kni.120.b`):**
- **若** 国家拥有变量 `kni_receive_events_about_building_capital_variable`：
    - `estate_type:burghers_estate` (市民阶层) 的阶层满意度获得 `estate_satisfaction_extreme_bonus`。
    - 社会价值观 `centralization_vs_decentralization` (中央集权 vs 地方分权) 向“左”移动 `societal_value_large_move_to_left`。
    - 获得相当于 `12` 倍月收入的金币。
    - 显示自定义提示 `because_we_opted_inwards_tt`。
- **否则**：
    - `estate_type:burghers_estate` (市民阶层) 的阶层满意度获得 `estate_satisfaction_extreme_bonus`。
    - 社会价值观 `centralization_vs_decentralization` (中央集权 vs 地方分权) 向“左”移动 `societal_value_move_to_left`。
    - 获得相当于 `4` 倍月收入的金币。

**背景介绍：**
此事件模拟了医院骑士团（KNI）在罗德岛建立并巩固其统治的时期。骑士团于1309年占领罗德岛，并将其作为对抗奥斯曼帝国扩张的前哨基地和新的行政中心。事件反映了骑士团在罗德岛进行基础建设、发展经济以及处理与当地市民阶层关系的决策过程，其效果差异取决于骑士团是否已启动建设首都的相关进程。

**完整事件代码：**
```pdx
flavor_kni.120 = {
	type = country_event
	title = flavor_kni.120.title
	desc = flavor_kni.120.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = KNI
		from = 1340.1.1
		to = 1405.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:rodos
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:rodos = { save_scope_as = target_location }
	}

	option = {
		name = flavor_kni.120.a

		if = {
			limit = { has_variable = kni_receive_events_about_building_capital_variable }
			scope:target_location = {
				change_development = development_weak_penalty
			}
			scope:target_location = {
				random_pop = {
					limit = {
						owner = root
						pop_type = pop_type:burghers
					}
					add_pop_size = {
						value = pop_size
						add = 0.25
					}
					add_pop_satisfaction = pop_satisfaction_severe_bonus
				}
			}
			custom_tooltip = because_we_opted_inwards_tt
		}
		else = {
			scope:target_location = { change_development = development_weak_penalty }
		}
	}

	option = {
		name = flavor_kni.120.b

		if = {
			limit = { has_variable = kni_receive_events_about_building_capital_variable }
			add_estate_satisfaction = { type = estate_type:burghers_estate
				value = estate_satisfaction_extreme_bonus
			}
			change_societal_value = {
				type = centralization_vs_decentralization
				value = societal_value_large_move_to_left
			}
			change_gold_effect = { scale = 12 }
			custom_tooltip = because_we_opted_inwards_tt
		}
		else = {
			add_estate_satisfaction = { type = estate_type:burghers_estate
				value = estate_satisfaction_extreme_bonus
			}
			change_societal_value = {
				type = centralization_vs_decentralization
				value = societal_value_move_to_left
			}
			change_gold_effect = { scale = 4 }
		}
	}
}
```