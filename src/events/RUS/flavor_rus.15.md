## flavor_rus.15 尼基塔·米宁与宗教改革

### 时间范围
**1640.1.1 - 1750.1.1**，每月有 **1%** 的概率触发。

### 触发条件
- 国家宗教为 **东正教**。
- 满足以下任一条件：
  - 人物 **rus_nikita_minin** 存活且在政府内阁中。
  - 社会价值观 **传统主义 vs 创新** 的数值大于 **20**。

### 关键效果
#### 选项 A：`flavor_rus.15.a`
- **历史选项**
- 增加 **宗教影响力**（严重增益）。
- 降低 **农民阶层** 和 **教士阶层** 的满意度（严重惩罚）。
- **额外条件效果**：如果人物 **rus_nikita_minin** 存活且在政府内阁中，则：
  - 再次增加 **宗教影响力**（严重增益）。
  - 再次降低 **教士阶层** 的满意度（严重惩罚）。
  - 显示自定义提示 `flavor_rus.15.tt1`。

#### 选项 B：`flavor_rus.15.b`
- **触发前提**：当前 **宗教影响力** 大于极端增益水平。
- 大幅降低 **宗教影响力**（极端惩罚）。
- 使社会价值观 **传统主义 vs 创新** 向左移动（趋向传统主义）。

#### 选项 C：`flavor_rus.15.c`
- **触发前提**：同时满足以下条件：
  - 拥有特权 **教士：强大的教区**，或 **教士阶层的权力** 大于 **0.2**。
  - 人物 **rus_nikita_minin** 存活且在政府内阁中。
- 增加 **稳定度**（轻微增益）。
- 为人物 **rus_nikita_minin** 添加角色修正 **拒绝在内阁任职**，持续时间为 **-1年**（模式为添加并延长）。
- 显示自定义提示 `flavor_rus.15.tt2`。

### 背景介绍
该事件反映了17至18世纪俄罗斯帝国在宗教与社会改革进程中的关键节点。尼基塔·米宁作为一位重要的宗教或政治人物，其立场与行动深刻影响了东正教会的权威、各阶层（尤其是农民与教士）的满意度，以及国家在传统与创新之间的平衡。事件的不同选项模拟了沙皇政府面对宗教影响力扩张、阶层矛盾与社会价值观冲突时可采取的不同政策路径及其带来的复杂后果。

### 完整事件代码
```pdx
flavor_rus.15 = {
	type = country_event
	title = flavor_rus.15.title
	desc = flavor_rus.15.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1640.1.1
		to = 1750.1.1
		monthly_chance = 1
	}

	trigger = {
		religion = religion:orthodox
		OR = {
			character:rus_nikita_minin ?= {
				is_alive = yes
				in_cabinet = yes
			}
			societal_value:traditionalist_vs_innovative > 20
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		capital = {
			save_scope_as = target_location
		}

		character:rus_nikita_minin ?= {
			save_scope_as = nikita_minin
		}
	}

	option = {
		name = flavor_rus.15.a
		historical_option = yes

		add_religious_influence = religious_influence_severe_bonus

		add_estate_satisfaction = { type = estate_type:peasants_estate
			value = estate_satisfaction_severe_penalty
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_penalty
		}

		if = {
			limit = {
				character:rus_nikita_minin ?= {
					is_alive = yes
					in_cabinet = yes
				}
			}
			add_religious_influence = religious_influence_severe_bonus

			add_estate_satisfaction = { type = estate_type:clergy_estate
				value = estate_satisfaction_severe_penalty
			}

			custom_tooltip = flavor_rus.15.tt1
		}
	}

	option = {
		name = flavor_rus.15.b
		trigger = {
			religious_influence > religious_influence_extreme_bonus
		}

		add_religious_influence = religious_influence_extreme_penalty

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
	}

	option = {
		name = flavor_rus.15.c
		trigger = {
			OR = {
				has_estate_privilege = estate_privilege:clergy_powerful_dioceses
				"estate_power(estate_type:clergy_estate)" > 0.2
			}
			character:rus_nikita_minin ?= {
				is_alive = yes
				in_cabinet = yes
			}
		}

		add_stability = stability_mild_bonus

		character:rus_nikita_minin = {
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}

		custom_tooltip = flavor_rus.15.tt2

	}

	historical_info = flavor_rus.15.historical_info

}
```