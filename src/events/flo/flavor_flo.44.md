## [flavor_flo.44] 新城市规划登记制度

**时间范围**：1370.1.1 - 1500.12.30（每月 1% 概率）

**触发条件**：
- 国家为 **FLO** 或 **TUS**。
- 社会价值观“集权化 vs 分权化”低于 15。
- 满足以下任一条件：
  - 统治者行政能力大于等于 70。
  - 国家拥有变量 `medici_in_power`。
  - 统治者总能力值大于等于 130。

**关键效果**：
- **选项 A (历史选项)**：
  - 首都所在区域所有本国拥有的地块，获得一次“发展度弱增益”。
  - 社会价值观“集权化 vs 分权化”向左移动（趋向集权化）。
  - 损失少量金钱。
- **选项 B**：
  - 获得一次“政府力量弱惩罚”。
  - 市民阶层满意度获得一次“阶层满意度轻微惩罚”。

**背景介绍**：
在文艺复兴时期的意大利城邦，如佛罗伦萨和托斯卡纳，随着商业的繁荣和城市人口的增加，传统的城市格局和管理模式面临挑战。为了更有效地管理城市空间、规范建筑、征收赋税并提升城市形象，一些开明的统治者或掌权的家族（如美第奇家族）开始推行系统性的城市规划与土地登记改革。这一事件反映了中央权力试图通过制度化的手段加强对城市资源的控制，以促进经济发展和巩固统治，但改革也伴随着财政投入和潜在的阶层矛盾。

**完整事件代码**：
```pdx
flavor_flo.44 = { #The New Urban Planning Registration System
	type = country_event
	title = flavor_flo.44.title
	desc = flavor_flo.44.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = FLO
		tag = TUS
		from = 1370.1.1
		to = 1500.12.30
		monthly_chance = 1
	}

	trigger = {
		societal_value:centralization_vs_decentralization < 15
		OR = {
			ruler ?= { adm >= 70 }
			has_variable = medici_in_power
			ruler ?= { total_abilities >= 130 }
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		capital = { save_scope_as = target_location }
	}

	option = {
		name = flavor_flo.44.a
		historical_option = yes

		capital.area = {
			every_location_in_area = {
				limit = {
					owner = ROOT
				}
				change_development = development_weak_bonus
			}

		}
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_flo.44.b

		add_government_power = government_power_weak_penalty
		add_estate_satisfaction = { type = estate_type:burghers_estate
			value = estate_satisfaction_mild_penalty
		}
	}
}
```