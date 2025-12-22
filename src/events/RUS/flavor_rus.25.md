## flavor_rus.25 俄罗斯绝对主义与议会制度

### 时间范围
**1740.1.1 - 1840.1.1**（每月 1% 概率触发）

### 触发条件
- 国家已采用政府改革：`russian_absolutism`（俄罗斯绝对主义）
- 国家拥有议会系统（`modifier:has_a_parliamentary_system = yes`）

### 关键效果
**选项 A（历史选项）**
- 社会价值观改变：`aristocracy_vs_plutocracy`（贵族制 vs 财阀制）向左移动（偏向贵族制）
- 所有阶层满意度严重下降：
  - 农民阶层
  - 贵族阶层
  - 市民阶层

**选项 B**
- 国家稳定度小幅下降
- 社会价值观改变：`serfdom_vs_free_subjects`（农奴制 vs 自由民）向右移动（偏向农奴制）
- 若统治者外交能力 > 75 或拥有“伟大”特质：
  - 获得政府力量小幅加成
  - 显示自定义提示：`flavor_rus.25.tt1`

### 背景介绍
该事件反映了18-19世纪俄罗斯帝国在绝对主义统治下尝试引入议会制度时面临的内在矛盾。沙皇专制传统与代议制理念的冲突，导致社会各阶层（农民、贵族、市民）普遍不满。统治者面临抉择：是坚持强化传统贵族-农奴体系，还是冒险推进有限改革并承担稳定风险。

### 完整事件代码
```pdx
flavor_rus.25 = {
	type = country_event
	title = flavor_rus.25.title
	desc = flavor_rus.25.desc
	image = "gfx/interface/illustrations/institutions/legalism.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1740.1.1
		to = 1840.1.1
		monthly_chance = 1
	}

	trigger = {
		has_reform = government_reform:russian_absolutism
		modifier:has_a_parliamentary_system = yes
	}

	immediate = {
		root = { save_scope_as = target_root_country }
	}

	option = {
		name = flavor_rus.25.a
		historical_option = yes

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_left }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_penalty }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_severe_penalty }
	}

	option = {
		name = flavor_rus.25.b

		add_stability = stability_mild_penalty

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_right }
		if = {
			limit = {
				ruler ?= {
					OR = {
						dip > 75
						has_character_modifier = great
					}
				}
			}
			add_government_power = government_power_mild_bonus
			custom_tooltip = flavor_rus.25.tt1
		}
	}

	historical_info = flavor_rus.25.historical_info
}
```