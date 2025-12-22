## [flavor_chi.108] 朝贡使团

**时间范围**  
事件为动态历史事件，无固定 `from` 和 `to` 日期，触发后立即执行。触发概率由游戏机制动态计算，代码中未指定 `monthly_chance`。

**触发条件**  
- 国际组织“天朝”（`international_organization:middle_kingdom`）存在。
- 该国际组织的领导国（`international_organization:middle_kingdom.leader_country`）存在。
- 当前国家是上述领导国的附属国。
- 附属关系类型为“朝贡国”（`tributary`）。

**关键效果**  
- **选项 A（AI 选择概率 70%）**：
  - 为国家添加名为 `chi_large_tributary_envoy` 的修正，持续 40 年（模式为叠加并延长）。
  - 有 50% 的概率，朝贡宗主国（领导国）将非静默触发事件 `flavor_chi.109`。
- **选项 B（AI 选择概率 30%）**：
  - 增加“温和降低”（`liberty_desire_mild_minus`）的独立倾向。

**背景介绍**  
该事件模拟了历史上中华朝贡体系下的外交互动。作为天朝体系内的朝贡国，派遣大规模使团前往宗主国朝觐是一项重要的外交义务与礼仪活动。使团的规模与表现，不仅关乎朝贡国的体面，也直接影响宗主国对其的观感与后续的外交待遇。事件反映了朝贡国在履行义务时，需要在展示忠诚、承担成本与维持自身利益之间做出的抉择。

**完整事件代码**
```pdx
flavor_chi.108 = {
	type = country_event
	title = flavor_chi.108.title
	desc = flavor_chi.108.desc

	trigger = {
		exists = international_organization:middle_kingdom
		exists = international_organization:middle_kingdom.leader_country
		is_subject_of = international_organization:middle_kingdom.leader_country
		is_subject_type = tributary
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		save_scope_as = origin_country
		overlord = {
			save_scope_as = target_country
		}
	}

	option = {
		name = flavor_chi.108.a

		ai_chance = {
			factor = 0.7
		}

		add_country_modifier = {
			mode = add_and_extend
			modifier = chi_large_tributary_envoy
			years = 40
		}

		random = {
			chance = 50
			scope:target_country = {
				trigger_event_non_silently = {
					id = flavor_chi.109
				}
			}
		}
	}

	option = {
		name = flavor_chi.108.b

		ai_chance = {
			factor = 0.3
		}

		add_liberty_desire = liberty_desire_mild_minus
	}
}
```