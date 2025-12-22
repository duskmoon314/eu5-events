## [flavor_tim.9] 帖木儿帝国波斯化改革

### 时间范围
- **起始日期**：1410.1.1
- **结束日期**：1500.1.1
- **触发概率**：每月 2% 概率

### 触发条件
事件仅在满足以下所有条件时可能触发：
- 国家为 **帖木儿帝国 (TIM)**。
- 国家**没有统治者**，或当前统治者**不是**人物 `chg_timur_lame_borjigin`（即帖木儿本人）。
- 国家人口中，属于 **伊朗文化组** 的人口比例 **大于 10%**。
- 国家的**主流文化不属于伊朗文化组**。
- 国家**政府类型为君主制**。

### 关键效果
事件提供两个选项：

**选项 A：flavor_tim.9.a**
- **历史选项**：是
- 将国家的主流文化更改为国内人口最多的 **伊朗文化组文化**。
- 解锁并立即采用政府改革 **`timurid_diwan_reform`**（帖木儿帝国迪万改革）。
- **贵族阶层满意度** 受到 **极端惩罚**。

**选项 B：flavor_tim.9.b**
- 国家主流文化获得 **极端加成** 的 **文化影响力** 与 **文化传统**。

### 背景介绍
帖木儿帝国在14世纪末由突厥化的蒙古征服者帖木儿建立，其统治核心位于中亚河中地区。随着帝国向西扩张，大量波斯语人口被纳入统治。帖木儿及其后继者面临着一个经典问题：是维持其突厥-蒙古军事精英的统治传统，还是采纳被征服的波斯官僚体系与文化以更有效地管理庞大的帝国。这一事件反映了帖木儿帝国统治阶层在15世纪逐渐“波斯化”的历史进程，即采纳波斯的行政制度（迪万）、语言和文化，以巩固对伊朗高原等核心领土的控制。

### 完整事件代码
```plaintext
flavor_tim.9 = {
	type = country_event
	title = flavor_tim.9.title
	desc = flavor_tim.9.desc
	historical_info = flavor_tim.9.historical_info

	dynamic_historical_event = {
		tag = TIM
		from = 1410.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		OR = {
			has_ruler = no
			ruler != character:chg_timur_lame_borjigin
		}
		culture_group_percentage_in_country = {
			culture_group = culture_group:iranian_group
			value > 0.1
		}
		NOT = { culture = { has_culture_group = culture_group:iranian_group } }
		government_type = government_type:monarchy
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:chg_timur_lame_borjigin ?= {
			save_scope_as = target_character
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}

		ordered_present_culture_in_country = {
			limit = {
				has_culture_group = culture_group:iranian_group
			}
			order_by = {
				save_temporary_scope_as = culture
                value = "root.culture_population_in_country(scope:culture)"
			}
			position = 0
			save_scope_as = target_culture
		}
	}

	option = {
		name = flavor_tim.9.a

		historical_option = yes

		change_culture = scope:target_culture

		unlock_government_reform_effect = {
			type = timurid_diwan_reform
		}
		add_reform = government_reform:timurid_diwan_reform

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_extreme_penalty
		}
	}

	option = {
		name = flavor_tim.9.b

		culture = {
			add_cultural_influence = cultural_influence_extreme_bonus
			add_cultural_tradition = cultural_tradition_extreme_bonus
		}
	}
}
```