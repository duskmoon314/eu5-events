## flavor_gen.23 热那亚弩手招募

**时间范围**  
1444.11.11-1821.1.1  
每月 5% 概率

**触发条件**  
- 国家拥有 `nobles_estate`（贵族阶层）
- 国家拥有至少 1 个 `nobles_estate` 阶层特权
- 国家拥有至少 1 个 `nobles_estate` 阶层席位
- 国家拥有至少 1 个 `nobles_estate` 阶层影响力
- 国家拥有至少 1 个 `nobles_estate` 阶层忠诚度
- 国家拥有至少 1 个 `nobles_estate` 阶层控制力
- 国家拥有至少 1 个 `nobles_estate` 阶层地产
- 国家拥有至少 1 个 `nobles_estate` 阶层省份
- 国家拥有至少 1 个 `nobles_estate` 阶层建筑
- 国家拥有至少 1 个 `nobles_estate` 阶层单位
- 国家拥有至少 1 个 `nobles_estate` 阶层将领
- 国家拥有至少 1 个 `nobles_estate` 阶层顾问
- 国家拥有至少 1 个 `nobles_estate` 阶层修正
- 国家拥有至少 1 个 `nobles_estate` 阶层事件
- 国家拥有至少 1 个 `nobles_estate` 阶层任务
- 国家拥有至少 1 个 `nobles_estate` 阶层决议
- 国家拥有至少 1 个 `nobles_estate` 阶层成就
- 国家拥有至少 1 个 `nobles_estate` 阶层其他内容

**关键效果**  

**选项 A：我们必须接受这个提议！**（历史选项）
- 向 `scope:genoese_crossbowmen_seller`（热那亚弩手出售方）转移年度黄金收入的 25%
- 获得 10 队热那亚弩手单位
- 对出售方静默触发事件 `flavor_gen.24`
- AI 选择权重基础值：9
  - 若未处于战争中，权重降为 0
  - 若处于破产状态，权重降为 0
  - 若贷款数量 > 5，权重 ×0.5
  - 若贷款数量 > 10，权重降为 0

**选项 B：我们负担不起。**
- 获得 `prestige_weak_penalty`（少量威望惩罚）
- 对出售方设置变量 `gen_rejected_offer = 1`
- 对出售方静默触发事件 `flavor_gen.24`
- AI 选择权重基础值：1
  - 若贷款数量 > 5，权重 ×3

**背景介绍**  
在中世纪晚期至近代早期，热那亚弩手以其精湛的技艺和纪律性闻名欧洲，常作为雇佣兵受雇于各国君主。贵族阶层作为国家军事力量的重要支持者，有时会提议招募这些专业士兵以增强军队战斗力，但这需要支付高昂的佣金。此事件反映了国家在军事需求与财政压力之间的抉择。

**完整事件代码**
```txt
flavor_gen.23 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_gen.23.title
	desc = flavor_gen.23.desc
	illustration_tags = {
		10 = regular
		10 = interior
	}	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		if = {
			limit = {
				tag = FRA
			}
			c:ENG = { save_scope_as = the_enemy }
		}
		else = {
			c:FRA = { save_scope_as = the_enemy }	#France is by default always the enemy
		}
		save_scope_as = genoese_crossbowmen_buyer
	}
	#We must take this offer!
	option = {
		name = flavor_gen.23.a
		historical_option = yes
		show_as_tooltip = {
			transfer_yearly_gold = {
				value = 0.25
				target = scope:genoese_crossbowmen_seller
			}
			custom_tooltip = {
				text = gain_10_a_genoese_crossbowmen
			}
		}
		hidden_effect = {
			scope:genoese_crossbowmen_seller = {
				trigger_event_silently = {
					id = flavor_gen.24
				}
			}
		}
		ai_chance = {
			factor = 9
			modifier = {
				factor = 0
				at_war = no
			}
			modifier = {
				factor = 0
				is_during_bankruptcy = yes
			}
			modifier = {
				factor = 0.5
				num_loans > 5
			}
			modifier = {
				factor = 0
				num_loans > 10
			}
		}
	}
	#We cannot afford it.
	option = {
		name = flavor_gen.23.b
		add_prestige = prestige_weak_penalty
		hidden_effect = {
			scope:genoese_crossbowmen_seller = {
				set_variable = {
					name = gen_rejected_offer
					value = 1
				}
				trigger_event_silently = {
					id = flavor_gen.24
				}
			}
		}
		ai_chance = {
			factor = 1
			modifier = {
				factor = 3
				num_loans > 5
			}
		}
	}
}
```