## flavor_mos.78 药房衙门

**时间范围**：1550.1.1 - 1650.1.1，每月 1% 概率触发

**触发条件**：
- 国家标签为 `MOS` 或 `RUS`。
- 君主满足以下任一条件：
  - 拥有 `terrible` 特质。
  - 行政能力 (`adm`) 大于 50。
- 国家没有摄政王。
- 国家已采用政府改革：`prikazi_reform`（衙门改革）。

**关键效果**：
- **选项 A (历史选项)**：
  - 启用 `enable_aptekarsky_cabinet_action` 行动。
  - 设置变量 `aptekarsky_prikaz_established = 1`。
  - 首都所有属于本国的贵族阶层人口获得 `pop_satisfaction_ultimate_bonus` 满意度加成。
  - 显示自定义提示 `flavor_mos.78.tt1`。
  - AI 选择此选项的概率因子为 1。
- **选项 B**：
  - 为 `clergy_estate`（教士阶层）增加 `estate_satisfaction_severe_bonus` 满意度。
  - AI 选择此选项的概率因子为 0.5。

**背景介绍**：
在16至17世纪的莫斯科公国（后为俄罗斯沙皇国），随着中央集权政府（衙门体系）的建立和国家治理的复杂化，对医疗、药物及宫廷健康管理的需求日益增长。此事件反映了在特定君主（或因其能力出众，或因其统治危机）的推动下，国家决定是否正式设立专门的“药房衙门”（Aptekarsky Prikaz），以系统管理医药事务、服务宫廷并提升贵族支持，或选择通过安抚宗教势力来维持稳定。

**完整事件代码**：
```pdx
flavor_mos.78 = {
	hide_portraits = yes
	type = country_event

	title = flavor_mos.78.title
	desc = flavor_mos.78.desc
	image = "gfx/interface/illustrations/situation/black_death.dds"

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1550.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	trigger = {

		ruler ?= {
			OR = {
				has_character_modifier = terrible
				adm > 50
			}
		}

		has_regent = no

		has_reform = government_reform:prikazi_reform

	}

	immediate = {

		capital = { save_scope_as = target_location }

		ruler = {
			save_scope_as = target_character
		}

	}

	option = {
		name = flavor_mos.78.a
		historical_option = yes

		custom_tooltip = {
			text = enable_aptekarsky_cabinet_action
			set_variable = { name = aptekarsky_prikaz_established value = 1 }
		}

		capital = {
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:nobles
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_bonus
			}
		}

		custom_tooltip = flavor_mos.78.tt1

		ai_chance = {
			factor = 1
		}

	}

	option = {
	name = flavor_mos.78.b

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.78.historical_info

}
```