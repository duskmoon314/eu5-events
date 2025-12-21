## flavor_ara.111 加冕困境

**时间范围**：无特定起止日期（`from` 和 `to` 未定义），事件在满足触发条件后持续有效。

**触发概率**：无特定月度概率（`monthly_chance` 未定义），满足触发条件后即可发生。

**触发条件**：
- 国家标签为 `ARA`（阿拉贡）。
- 政府类型为君主制（`government_type:monarchy`）。

**关键效果**：
- **选项 A (flavor_ara.111.a)**：
  - 花费相当于2个月收入的金钱（`change_gold_effect = { scale = -2.00 }`）。
  - 获得大量政府力量（`add_government_power = government_power_extreme_bonus`）。
  - 贵族阶层满意度小幅提升（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }`）。
  - 神职人员阶层满意度小幅下降（`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }`）。
  - **条件性效果**：如果教宗国（`PAP`）存在且阿拉贡宗教为天主教，则教宗国对阿拉贡获得“落后君主”意见修正（`add_opinion = { target = root modifier = opinion_backward_monarch }`）。

- **选项 B (flavor_ara.111.b)**：
  - **触发前提**：教宗国（`PAP`）存在且阿拉贡宗教为天主教。
  - 花费相当于2个月收入的金钱（`change_gold_effect = { scale = -2.00 }`）。
  - 宗教影响力小幅提升（`add_religious_influence = religious_influence_mild_bonus`）。
  - 贵族阶层满意度小幅下降（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }`）。
  - 神职人员阶层满意度小幅提升（`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }`）。
  - 教宗国对阿拉贡获得“支持性君主”意见修正（`add_opinion = { target = root modifier = opinion_supportive_monarch }`）。

- **选项 C (flavor_ara.111.c)**：
  - 花费相当于2个月收入的金钱（`change_gold_effect = { scale = -2.00 }`）。
  - 威望小幅提升（`add_prestige = prestige_mild_bonus`）。
  - 政府力量小幅提升（`add_government_power = government_power_mild_bonus`）。
  - 神职人员阶层满意度小幅下降（`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }`）。
  - **条件性效果**：如果教宗国（`PAP`）存在，则教宗国对阿拉贡获得“落后君主”意见修正。
  - **隐藏效果**：在阿拉贡地区（`area:aragon_area`）内，所有由玩家拥有的贵族人口（`pop_type:nobles`）将遭受严重的满意度惩罚（`add_pop_satisfaction = pop_satisfaction_severe_penalty`）。

**背景介绍**：
此事件模拟了阿拉贡君主在加冕典礼前后可能面临的政治与宗教困境。加冕仪式不仅是权力的正式交接，也是平衡国内贵族、教会势力以及对外（尤其是与教宗国）关系的关键时刻。君主需要在巩固自身权力、取悦国内不同阶层以及维护与罗马教廷的关系之间做出艰难抉择，每一个决定都将对王国的稳定和外交态势产生深远影响。

**完整事件代码**：
```pdxscript
flavor_ara.111 = { #The Coronation Dilemma
	type = country_event
	title = flavor_ara.111.title
	desc = flavor_ara.111.desc

	trigger = {
		tag = ARA
		government_type = government_type:monarchy
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_ara.111.a
		change_gold_effect = { scale = -2.00 }
		add_government_power = government_power_extreme_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate	value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate	value = estate_satisfaction_mild_penalty }
		if = {
			limit = {
				country_exists = c:PAP
				c:ARA = {
					religion = religion:catholic
				}
			}
			c:PAP = {
				add_opinion = { target = root modifier = opinion_backward_monarch }
			}
		}
	}

	option = {
		name = flavor_ara.111.b
		trigger = {
			country_exists = c:PAP
			c:ARA = {
				religion = religion:catholic
			}
		}
		change_gold_effect = { scale = -2.00 }
		add_religious_influence = religious_influence_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate	value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:clergy_estate	value = estate_satisfaction_mild_bonus }
		c:PAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}
	}

	option = {
		name = flavor_ara.111.c
		change_gold_effect = { scale = -2.00 }
		add_prestige = prestige_mild_bonus
		add_government_power = government_power_mild_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate	value = estate_satisfaction_mild_penalty }
		if = {
			limit = {
				country_exists = c:PAP
			}
			c:PAP = {
				add_opinion = { target = root modifier = opinion_backward_monarch }
			}
		}
		custom_tooltip = flavor_ara.111.c.tt
		hidden_effect = {
			area:aragon_area = {
				every_location_in_area = {
					every_pop = {
						limit = {
							owner = root
							pop_type = pop_type:nobles
						}
						add_pop_satisfaction = pop_satisfaction_severe_penalty
					}
				}
			}
		}
	}
}
```