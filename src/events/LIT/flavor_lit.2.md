## flavor_lit.2 立陶宛的加尔文主义传播

### 时间范围
**1590年1月1日 - 1610年1月1日**
- 触发概率：每月 5%

### 触发条件
- 国家为 **立陶宛 (LIT)**。
- 宗教 **加尔文宗 (calvinist)** 在游戏中已启用 (`is_religion_enabled = yes`)。

### 关键效果
#### 选项 A：flavor_lit.2.a
- **历史选项**：是
- **核心效果**：
  - 在非加尔文宗主流的省份中，10%的基督教人口将皈依加尔文宗。
  - 所有加尔文宗人口获得 **极端满意度加成**。
  - 社会价值观向 **灵性主义 (spiritualist)** 方向大幅移动。
  - 损失 **大量政府权力**。
  - 损失 **大量宗教影响力**。

#### 选项 B：flavor_lit.2.b
- **核心效果**：
  - 在非加尔文宗主流的省份中，10%的基督教人口将皈依加尔文宗。
  - 所有加尔文宗人口遭受 **极端满意度惩罚**。
  - 社会价值观向 **人文主义 (humanist)** 方向大幅移动。
  - 获得 **大量政府权力**。
  - 获得 **少量宗教影响力**。

### 背景介绍
16世纪末至17世纪初，正值宗教改革思潮席卷欧洲之际。立陶宛大公国作为一个多民族、多宗教的东欧大国，其贵族阶层中加尔文主义的影响力逐渐增强。这一事件模拟了加尔文宗信仰在立陶宛基督教人口中的传播过程，以及统治者对此现象可能采取的两种不同态度：或是支持并接纳新教改革，或是试图压制其影响以维持传统秩序。无论选择哪条道路，都将深刻影响国家的宗教格局、社会稳定和统治者的权威。

### 完整事件代码
```pdx
flavor_lit.2 = {
	type = country_event
	title = flavor_lit.2.title
	desc = flavor_lit.2.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = LIT
		from = 1590.1.1
		to = 1610.1.1
		monthly_chance = 5
	}

	trigger = {
		religion:calvinist = { is_religion_enabled = yes}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ordered_owned_location = {
			limit = {
				NOT = { dominant_religion = religion:calvinist }
			}

			order_by = population

			max = {
				value = 1
				add = {
					value = num_locations
					divide = 5
				}
			}

			every_pop = {
				limit = {
					NOT = { religion = religion:calvinist }
					religion.group = religion_group:christian
				}
				split_pop = {
					fraction = 0.10
					religion = religion:calvinist
				}
			}
		}
	}

	option = {
		name = flavor_lit.2.a
		historical_option = yes

		custom_tooltip = many_pops_will_become_calvinist_in_christian_locations_tt

		custom_tooltip = {
			text = calvinist_pops_gain_25_satisfaction
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						religion = religion:calvinist
					}
				}
				every_pop = {
					limit = {
						owner = root
						religion = religion:calvinist
					}
					add_pop_satisfaction = pop_satisfaction_extreme_bonus
				}
			}
		}
		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_huge_move_to_right
		}
		add_government_power = government_power_extreme_penalty
		add_religious_influence_if_valid = { VALUE = religious_influence_extreme_penalty }
	}
	option = {
		name = flavor_lit.2.b
		custom_tooltip = many_pops_will_become_calvinist_in_christian_locations_tt

		custom_tooltip = {
			text = calvinist_pops_lose_33_satisfaction
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						religion = religion:calvinist
					}
				}
				every_pop = {
					limit = {
						owner = root
						religion = religion:calvinist
					}
					add_pop_satisfaction = pop_satisfaction_extreme_penalty
				}
			}
		}
		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_huge_move_to_left
		}
		add_government_power = government_power_extreme_bonus
		add_religious_influence_if_valid = { VALUE = religious_influence_weak_bonus }
	}
}
```