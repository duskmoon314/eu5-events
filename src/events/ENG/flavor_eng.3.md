## flavor_eng.3 亨利七世的统治与《反圈地法》

### 时间范围
- **发生时间**：1485.1.1 - 1509.1.1
- **触发概率**：每月 10% 概率

### 触发条件
事件仅对英格兰（`ENG`）或大不列颠（`GBR`）触发一次。需满足以下任一条件：
1.  **农村动荡**：在 `great_britain_region` 地区，拥有超过3个农村地点，且其中至少有一个地点存在 `pop_type:peasants`（农民阶层）且其满意度（`pop_satisfaction`）低于或等于 50%。
2.  **社会价值失衡**：社会价值 `aristocracy_vs_plutocracy`（贵族制 vs 财阀制）小于或等于 -10。

### 关键效果
事件提供两个选项，其中一个为历史选项。

- **选项 A (flavor_eng.3.a)**
  - **历史选项**：是
  - **效果**：
    - `estate_type:nobles_estate`（贵族阶层）满意度：`estate_satisfaction_severe_penalty`（严重惩罚）。
    - `estate_type:peasants_estate`（农民阶层）满意度：`estate_satisfaction_severe_bonus`（严重奖励）。
    - 社会价值 `serfdom_vs_free_subjects`（农奴制 vs 自由民）向右侧（`societal_value_move_to_right`）移动。

- **选项 B (flavor_eng.3.b)**
  - **效果**：
    - `estate_type:nobles_estate`（贵族阶层）满意度：`estate_satisfaction_severe_bonus`（严重奖励）。
    - `estate_type:peasants_estate`（农民阶层）满意度：`estate_satisfaction_severe_penalty`（严重惩罚）。
    - 社会价值 `aristocracy_vs_plutocracy`（贵族制 vs 财阀制）向左侧（`societal_value_move_to_left`）移动。

### 背景介绍
此事件模拟了英格兰国王亨利七世（1485-1509年在位）统治时期面临的社会经济挑战。玫瑰战争结束后，亨利七世致力于巩固都铎王朝的统治并恢复国内秩序。然而，贵族圈地运动导致大量农民失去土地，农村社会动荡不安。为了稳定王权、安抚民众并限制贵族势力过度扩张，亨利七世颁布了早期的《反圈地法》，试图在贵族特权与农民生计之间寻求平衡。这一政策深刻地影响了英格兰的社会结构和未来的发展轨迹。

### 完整事件代码
```pdx
flavor_eng.3 = {
	type = country_event
	fire_only_once = yes
	title = flavor_eng.3.title
	desc = flavor_eng.3.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1485.1.1
		to = 1509.1.1
		monthly_chance = 10
	}

	trigger = {
		OR = {
			any_owned_rural_location = {
				count > 3
				region = region:great_britain_region
				any_pop = {
					pop_type = pop_type:peasants
					pop_satisfaction <= 0.50
				}
			}
			societal_value:aristocracy_vs_plutocracy <= -10
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_eng.3.a
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
		add_estate_satisfaction = { type = estate_type:peasants_estate
			value = estate_satisfaction_severe_bonus
		}
		change_societal_value = {
			type = serfdom_vs_free_subjects
			value = societal_value_move_to_right
		}
	}

	option = {
		name = flavor_eng.3.b
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_bonus
		}
		add_estate_satisfaction = { type = estate_type:peasants_estate
			value = estate_satisfaction_severe_penalty
		}
		change_societal_value = {
			type = aristocracy_vs_plutocracy
			value = societal_value_move_to_left
		}
	}

	historical_info = flavor_eng.3.historical_info
}
```