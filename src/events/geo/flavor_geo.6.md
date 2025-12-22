## flavor_geo.6 格鲁吉亚的回应

**时间范围**：无明确 `from` 与 `to` 日期限制，为动态历史事件，无 `monthly_chance` 概率设定。

**触发条件**：
- 此事件为动态触发，具体触发逻辑由游戏引擎控制，代码中未明确列出 `trigger` 字段。事件选项的触发条件如下：
  - **选项A**：要求触发国与马穆鲁克（`c:MAM`）之间存在**相互的、脚本定义（scripted）的同盟关系**。
  - **选项B**：要求触发国与马穆鲁克（`c:MAM`）之间**不存在**相互的、脚本定义的同盟关系。

**关键效果**：
- **选项A (flavor_geo.6.a)**：
  - **历史选项**：否（代码中未标记 `historical_option = yes`）
  - 与马穆鲁克（`c:MAM`）互相获得“保护基督教少数群体”观点的正面修正。
  - 在马穆鲁克（`c:MAM`）与格鲁吉亚（`c:GEO`）之间创建一个同盟关系。
- **选项B (flavor_geo.6.b)**：
  - **历史选项**：否（代码中未标记 `historical_option = yes`）
  - 触发国损失少量威望（`prestige_mild_penalty`）。
  - 与马穆鲁克（`c:MAM`）互相获得“拒绝援助”观点的负面修正。

**背景介绍**：
该事件模拟了高加索地区的基督教王国格鲁吉亚，在面对地区强权（如马穆鲁克苏丹国）时的外交抉择。格鲁吉亚作为基督教飞地，长期处于穆斯林势力的包围之中，其生存策略往往需要在寻求保护、保持独立或进行妥协之间取得平衡。事件反映了格鲁吉亚统治者如何根据与马穆鲁克现存的关系（尤其是是否存在同盟），来回应来自南方的某种要求或提议，不同的选择将直接影响两国关系与格鲁吉亚的声望。

**完整事件代码**：
```eu5
flavor_geo.6 = { #The [target_country2.GetAdjectiveWithNoTooltip] Response
	type = country_event
	title = flavor_geo.6.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					has_mutual_scripted_relation = {
						type = relation_type:alliance
						target = c:MAM
					}
				}
				desc = flavor_geo.6.desc.a
			}
			triggered_desc = {
				desc = flavor_geo.6.desc.b
			}
		}
	}

	illustration_tags = {
		10 = interior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_geo.6.a
		trigger = {
			has_mutual_scripted_relation = {
				type = relation_type:alliance
				target = c:MAM
			}
		}

		custom_tooltip = every_christian_pop_gains_25_satisfaction_tt
		show_as_tooltip = {
			add_opinion_mutual_effect = {
				target = c:MAM
				modifier = opinion_protected_christian_minorities
			}
			create_relation = {
				first = c:MAM
				second = c:GEO
				type = relation_type:alliance
			}
		}
	}
	option = {
		name = flavor_geo.6.b
		trigger = {
			NOT = {
				has_mutual_scripted_relation = {
					type = relation_type:alliance
					target = c:MAM
				}
			}
		}


		add_prestige = prestige_mild_penalty
		add_opinion_mutual_effect = {
			target = c:MAM
			modifier = denied_aid
		}
	}
}
```