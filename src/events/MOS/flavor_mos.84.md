## flavor_mos.84 东正教会的巩固

**时间范围**：1570.1.1 - 1670.1.1（每月 1% 概率）
**所属文件**：temp/MOS/flavor_mos.84.txt

### 触发条件
- 国家宗教为 **东正教**。
- 国家拥有并控制 **诺夫哥罗德** 地区。
- 满足以下任一条件：
  - 内阁中至少有一位成员属于 **神职人员阶层**。
  - **神职人员阶层** 的阶层影响力大于 30%。

### 关键效果
1.  **选项 A** (历史选项)
    - 为文化添加 **温和的文化影响力加成**。
    - AI 选择权重：1。

2.  **选项 B**
    - 使社会价值观 **传统主义 vs 创新** 向左移动（偏向传统主义）。
    - AI 选择权重：0.5。

3.  **选项 C**
    - 为 **神职人员阶层** 添加 **显著的阶层满意度加成**。
    - AI 选择权重：0.5。

4.  **选项 D**
    - 为国家添加持续 **5年** 的修正 **“严格的斋戒与祈祷”**。
    - AI 选择权重：0.5。

### 背景介绍
在16世纪末至17世纪，莫斯科大公国（或俄罗斯）在统一罗斯土地、特别是控制古老的诺夫哥罗德后，面临着整合与巩固的挑战。东正教会在这一时期是国家意识形态和社会结构的重要支柱。本事件模拟了统治者在控制关键地区后，如何应对并利用神职人员阶层的影响力，以塑造国家文化、社会价值观或直接获取教会支持的不同策略选择。

### 完整事件代码
```pdx
flavor_mos.84 = {
	type = country_event

	title = flavor_mos.84.title
	desc = flavor_mos.84.desc

	fire_only_once = yes
	
	illustration_tags = {
		10 = happy
		10 = interior
	}

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1570.1.1
		to = 1670.1.1
		monthly_chance = 1
	}

	trigger = {

		religion = religion:orthodox

		location:novgorod = {
			owner = root
			controller = root
		}

		OR = {
			any_cabinet_character = {
				count > 0
				has_estate = estate_type:clergy_estate
			}
			"estate_power(estate_type:clergy_estate)" > 0.3
		}
	}

	immediate = {

		capital = { save_scope_as = target_location }

		event_illustration_estate_effect = { foreground = estate_type:clergy_estate	background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_mos.84.a
		historical_option = yes

		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
	name = flavor_mos.84.b

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_mos.84.c

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_mos.84.d

		add_country_modifier = {
			modifier = stringent_fasting_and_prayer
			years = 5
		}

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.84.historical_info

}
```