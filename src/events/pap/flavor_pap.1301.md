## [flavor_pap.1301] 教皇国宗教皈依事件

**时间范围**  
无明确 `from` 和 `to` 日期限制，无 `monthly_chance` 概率设定。

**触发条件**  
事件代码中未包含 `trigger` 字段，表明该事件可能由特定脚本或条件直接调用，而非基于常规的月度概率或时间范围触发。

**关键效果**  
- **选项 A (历史选项)**  
  - 在目标省份（一个随机拥有的港口省份）中，所有非天主教人口将有 **25%** 的比例分裂并皈依天主教。
  - 在随机拥有的另一个省份中，所有人口将获得 **严重惩罚级别** 的满意度下降。

- **选项 B**  
  - 在目标省份（一个随机拥有的港口省份）中，所有非天主教人口将 **100%** 分裂并皈依天主教。
  - 所有已知教皇国（PAP）或自身为教皇国的天主教国家将对事件发起国增加 **“接受耶稣会士”** 观点的正面修正。
  - 事件发起国将遭受 **极端惩罚级别** 的稳定性下降。

**背景介绍**  
该事件模拟了教皇国在其控制下的港口地区推行宗教皈依政策的情景。作为天主教世界的中心，教皇国时常面临如何在其领土，尤其是重要的贸易与交通枢纽（港口），处理非天主教人口并推广信仰的问题。事件提供了两种策略：一种是相对温和、分阶段的部分皈依（历史选项），但这可能引发当地民众的不满；另一种是激进的全盘皈依，虽能赢得广大天主教国家的好感，却会严重冲击本国的稳定。这反映了历史上宗教权威在巩固信仰与维持社会秩序之间所面临的典型抉择。

**完整事件代码**
```plaintext
flavor_pap.1301 = {
	type = country_event
	title = flavor_pap.1301.title
	desc = flavor_pap.1301.desc

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		if = {
			limit = {
				is_ai = no
			}
			event_illustration_estate_background_effect = { background = estate_type:clergy_estate }
			c:PAP = {
				event_illustration_estate_foreground_effect = { foreground = estate_type:clergy_estate }
			}
		}
		random_owned_location = {
			limit = {
				is_port = yes
			}
			province_definition = {
				save_scope_as = target_province
			}
		}
	}

	option = {
		name = flavor_pap.1301.a
		historical_option = yes

		scope:target_province = {
			every_location_in_province_definition = {
				every_pop = {
					limit = {
						NOT = {
							religion = religion:catholic
						}
					}
					split_pop = {
						fraction = 0.25
						religion = religion:catholic
					}
				}
			}
			random_owned_location = {
				every_pop = {	add_pop_satisfaction = pop_satisfaction_severe_penalty	}
			}
		}
	}
	option = {
		name = flavor_pap.1301.b
		scope:target_province = {
			every_location_in_province_definition = {
				every_pop = {
					limit = {
						NOT = {
							religion = religion:catholic
						}
					}
					split_pop = {
						fraction = 1.00
						religion = religion:catholic
					}
				}
			}
		}
		custom_tooltip = all_catholic_will_love_tt
		hidden_effect = {
			every_country = {
				limit = {
					religion = religion:catholic
					OR = {
						knows_country = root
						tag = PAP
					}
				}
				add_opinion = { target = prev modifier = opinion_accepted_jesuits }
			}
		}
		add_stability = stability_extreme_penalty
	}
}
```