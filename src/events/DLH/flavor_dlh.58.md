## flavor_dlh.58 德里苏丹国宫廷奴隶制

**时间范围**：1337.1.1 - 1380.1.1（每月 2% 概率）

**触发条件**：
- 事件仅能触发一次。
- 动态历史事件，仅限国家标签为 `DLH`（德里苏丹国）的国家。
- 触发时间必须在1337年1月1日至1380年1月1日之间。

**关键效果**：
- **选项 A (flavor_dlh.58.a)**：
  - 效果：增加 **0.25** 年度人力。
  - 社会价值观：`land_vs_naval`（陆军与海军侧重）向“左侧”移动（即更倾向于陆军）。
  - AI选择概率基础为 **50%**。若国家当前人力低于其年度人力，则AI选择此选项的概率因子 **×2**。

- **选项 B (flavor_dlh.58.b)**：
  - 效果：
    1. 增加大量政府力量 (`government_power_extreme_bonus`)。
    2. 增加少量稳定度 (`stability_mild_bonus`)。
    3. 为国家添加名为 `dlh_slaves_in_cabinet` 的修正，持续 **10** 年（模式为替换）。
  - AI选择概率基础为 **50%**。若国家稳定度低于 **50**，或政府力量低于 **50**，则AI选择此选项的概率因子 **×2**。

**背景介绍**：
在德里苏丹国时期（特别是14世纪），宫廷中大量使用奴隶（“班达尔甘”或“马穆鲁克”）担任行政和军事要职是一个显著特征。这些奴隶出身的官员往往对苏丹更为忠诚，成为巩固王权、制衡传统贵族（如“伊克塔”持有者）的重要力量。此事件反映了苏丹在加强中央集权时面临的选择：是依赖传统的军事贵族（选项A，增强陆军人力），还是进一步提拔和制度化奴隶官僚体系以直接掌控行政与稳定（选项B）。

**完整事件代码**：
```pdx
flavor_dlh.58 = {
	type = country_event
	title = flavor_dlh.58.title
	desc = flavor_dlh.58.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DLH
		from = 1337.1.1
		to = 1380.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_dlh.58.a

		ai_chance = {
			factor = 0.5
			modifier = {
				factor = 2
				manpower < yearly_manpower
			}
		}
		
		add_yearly_manpower = 0.25

		change_societal_value = {
			type = land_vs_naval
			value = societal_value_move_to_left
		}
	}

	option = {
		name = flavor_dlh.58.b

		ai_chance = {
			factor = 0.5

			modifier = {
				factor = 2
				stability < 50
			}
			modifier = {
				factor = 2
				government_power < 50
			}
		}
		
		add_government_power = government_power_extreme_bonus
		add_stability = stability_mild_bonus
		add_country_modifier = {
			mode = replace
			modifier = dlh_slaves_in_cabinet
			years = 10
		}
	}
}
```