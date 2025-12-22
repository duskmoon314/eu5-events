## [flavor_cas.1803] 向公社社员让步

**时间范围**：1500.1.1 - 1650.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有统治者。
- 国家拥有变量 `support_the_rebels`。
- 国内不存在名为 `comuneros_rebels` 的叛军。

**关键效果**：
- **历史选项**：选项 `flavor_cas.1803.a`
  - 解锁并启用政策 `dop_law_comuneros_parliament`。
  - 增加少量稳定度。
  - 使社会价值观 `aristocracy_vs_plutocracy` 向右移动（即偏向贵族一方）。
  - 如果国家拥有修正 `comuneros_rebellion`，则移除该修正。

**背景介绍**：
该事件反映了16世纪西班牙卡斯蒂利亚王国（CAS）面对“公社社员”（Comuneros）起义时的政治抉择。公社社员起义是一场由卡斯蒂利亚城市公社领导的、反对国王查理一世（卡洛斯一世）中央集权和外国顾问势力的重大反抗运动。事件模拟了王室在特定条件下（如曾支持过叛军但当前叛军已被镇压）向城市资产阶级（市民阶层）做出让步，通过承认“公社社员议会”法律来安抚地方势力、恢复稳定的历史情景。

**完整事件代码**：
```pdx
flavor_cas.1803 = { #Conceded to the Comuneros
	type = country_event
	title = flavor_cas.1803.title
	desc = flavor_cas.1803.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		from = 1500.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler = {
			save_scope_as = target_ruler
		}
	}

	trigger = {
		has_ruler = yes
		has_variable = support_the_rebels
		NOT = {
			any_rebel = {
				rebel_name_key = comuneros_rebels
			}
		}
	}

	option = {
		name = flavor_cas.1803.a

		unlock_policy_effect = { type = dop_law_comuneros_parliament }
		add_policy = policy:dop_law_comuneros_parliament
		add_stability = stability_mild_bonus
		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_right }
		if = {
			limit = {
				has_country_modifier = comuneros_rebellion
			}
			remove_country_modifier = comuneros_rebellion
		}
	}
}
```