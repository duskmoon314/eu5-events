## flavor_gen.7 热那亚在克里米亚的统治

### 时间范围
1441.1.1 - 1537.1.1，每月 5% 概率触发

### 触发条件
- 国家拥有 `kaffa` 地区。
- 国家首都位于 `western_europe` 次大陆。
- 国家拥有变量 `codified_liber_gazerie`。

### 关键效果
**选项 A (历史选项)**
- 花费 5 金币。
- 在 `crimea_area` 地区内，所有玩家拥有的地块：
  - 获得 `control_radical_bonus` 控制度修正。
  - 地块上所有属于玩家的阶层获得 `pop_satisfaction_mild_bonus` 满意度修正。
- 国家获得 `stability_mild_bonus` 稳定度修正。

**选项 B**
- 国家获得 `government_power_weak_bonus` 政府点数修正。

### 背景介绍
此事件模拟了热那亚共和国在其海外殖民地，特别是克里米亚半岛的卡法（Kaffa）地区的统治与管理。热那亚通过其强大的海军和贸易网络，在黑海沿岸建立了繁荣的殖民地，卡法是其重要的贸易中心和奴隶市场。事件反映了热那亚在维持这片遥远领土的秩序、控制力以及处理当地阶层关系时所面临的抉择。

### 完整事件代码
```plaintext
flavor_gen.7 = {
	type = country_event
	title = flavor_gen.7.title
	desc = flavor_gen.7.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = GEN
		from = 1441.1.1
		to = 1537.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = exterior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	trigger = {
		owns = location:kaffa
		capital.sub_continent = sub_continent:western_europe
		has_variable = codified_liber_gazerie
	}
	option = {
		name = flavor_gen.7.a
		historical_option = yes
		change_gold_effect = { scale = -5 }
		area:crimea_area = {
			every_location_in_area = {
				limit = {
					owner ?= ROOT
				}
				change_control = control_radical_bonus
				every_pop = {
					limit = {
						owner = root
					}
					add_pop_satisfaction = pop_satisfaction_mild_bonus
				}
			}
		}
		add_stability = stability_mild_bonus
	}
	option = {
		name = flavor_gen.7.b
		add_government_power = government_power_weak_bonus
	}
	after = {
		remove_variable = codified_liber_gazerie
	}
}
```