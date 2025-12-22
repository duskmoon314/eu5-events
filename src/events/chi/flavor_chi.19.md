## flavor_chi.19 高层友谊

**时间范围**  
无特定时间范围（无 `from` 和 `to` 字段），事件可随时触发。触发概率未指定（无 `monthly_chance` 字段）。

**触发条件**  
- 国家标签为 `CHI`（即控制中国）。
- 内阁中至少拥有两名或更多内阁成员（`any_cabinet_character` 数量大于1）。

**关键效果**  
**选项 A（`flavor_chi.19.a`）**  
- 获得政府权力：基于随机选取的两名内阁成员（`target_character` 和 `target_character2`）的总能力值之和除以50，并加上 `government_power_mild_bonus` 修正（结果向上取整）。
- 增加稳定度：基于上述两名内阁成员的总能力值之和除以50，并加上 `stability_mild_bonus` 修正（结果向上取整）。

**选项 B（`flavor_chi.19.b`）**  
- **若统治者或摄政（`target_character3`）已拥有特质“善于纳谏”（`well_advised`）或拥有超过2个特质**：则随机选取的两名内阁成员（`target_character` 和 `target_character2`）各增加2点行政（`adm`）、外交（`dip`）和军事（`mil`）能力。
- **否则**：为统治者或摄政添加特质“善于纳谏”（`well_advised`）。

**背景介绍**  
在国家治理中，高层官员之间的私人关系与协作往往能显著影响行政效率与朝廷稳定。当两位或更多内阁成员建立起紧密的私人纽带时，他们之间的默契与合作可能转化为更高效的决策过程，从而为国家带来额外的政府权力与内部稳定。同时，若最高统治者善于倾听并采纳这些亲密盟友的建议，也可能进一步强化内阁成员的个人能力，或使统治者自身获得“善于纳谏”的美名。

**完整事件代码**  
```pdx
flavor_chi.19 = {	#Friendship in High Places
	hide_portraits = yes
	type = country_event
	title = flavor_chi.19.title
	desc = flavor_chi.19.desc

	trigger = {
		tag = CHI
		any_cabinet_character ?= {
			count > 1
		}
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_cabinet_character = {
			save_scope_as = target_character
		}
		random_cabinet_character = {
			limit = {
				this != scope:target_character
			}
			save_scope_as = target_character2
		}
		ruler_or_regent ?= { save_scope_as = target_character3 }
	}

	option = {
		name = flavor_chi.19.a

		custom_tooltip = based_on_the_abilities_of_cabinet_tt
		add_government_power = {
			add = {
				value = scope:target_character.total_abilities
			}
			add = {
				value = scope:target_character2.total_abilities
			}
			divide = 50
			add = government_power_mild_bonus
			ceiling = yes
		}
		add_stability = {
			add = {
				value = scope:target_character.total_abilities
			}
			add = {
				value = scope:target_character2.total_abilities
			}
			divide = 50
			add = stability_mild_bonus
			ceiling = yes
		}
	}

	option = {
		name = flavor_chi.19.b


		if = {
			limit = {
				scope:target_character3 = {
					OR = {
						has_trait = well_advised
						num_of_traits > 2
					}
				}
			}
			scope:target_character = {
				add_adm = 2
				add_dip = 2
				add_mil = 2
			}
			scope:target_character2 = {
				add_adm = 2
				add_dip = 2
				add_mil = 2
			}

		}
		else = {
			scope:target_character3 = { add_trait = trait:well_advised }
		}
	}
}
```