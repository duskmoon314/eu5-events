## [flavor_lit.5] 立陶宛-波兰王室联姻

### 时间范围
**1370.1.1 - 1530.1.1** (每月 5% 概率触发)

### 触发条件
- 国家宗教为 **天主教**。
- 国家统治者或摄政 **拥有可用的联姻席位**。
- 国家 **不是附庸国**。
- 国家 **未处于战争状态**。

### 关键效果
**选项 A: `flavor_lit.5.a` (历史选项)**
- 获得 **大量政府力量加成** (`add_government_power = government_power_extreme_bonus`)。
- 设置一个隐藏变量 (`set_variable = accepted_marriage_variable`)。
- 显示一个自定义提示 (`custom_tooltip = lit_should_poland_accept_tt`)。

**选项 B: `flavor_lit.5.b`**
- 获得 **大量政府力量惩罚** (`add_government_power = government_power_extreme_penalty`)。
- 波兰 (`c:POL`) 获得对本国 (`ROOT`) 为期 **10年** 的 **宣称王位宣战理由** (`casus_belli:cb_claim_throne`)。

### 背景介绍
该事件模拟了14世纪末至16世纪初，立陶宛大公国与波兰王国之间为巩固联盟、应对共同威胁而进行的王室联姻尝试。这一时期，两国关系复杂，既有合作对抗条顿骑士团等外部敌人的需求，也存在因王位继承问题而产生的潜在冲突。联姻是当时欧洲王室巩固政治联盟、解决继承争端或引发新的继承主张的常见手段。

### 完整事件代码
```pdx
flavor_lit.5 = {
	hide_portraits = yes
	type = country_event

	title = flavor_lit.5.title
	desc = flavor_lit.5.desc
	historical_info = flavor_lit.5.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = LIT
		from = 1370.1.1
		to = 1530.1.1
		monthly_chance = 5
	}

	trigger = {
		religion = religion:catholic
		ruler_or_regent = { has_available_marriage_slot = yes }
		is_subject = no
		at_war = no
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		ruler_or_regent = {
			save_scope_as = target_character
		}
		c:POL = {
			ruler_or_regent = {
				save_scope_as = target_character2
				if = {
					limit = {
						any_child = {
							is_alive = yes
							is_adult = yes
							has_available_marriage_slot = yes
							NOT = { is_same_gender = c:LIT.ruler }
							NOT = { is_close_relative = c:LIT.ruler }
							modifier:blocked_from_marriage = no
							NOT = {
								root.ruler_or_regent ?= {
									is_same_gender = PREV
								}
							}
						}
					}
					random_child = {
						limit = {
							is_alive = yes
							is_adult = yes
							has_available_marriage_slot = yes
							NOT = { is_same_gender = c:LIT.ruler }
							NOT = { is_close_relative = c:LIT.ruler }
							modifier:blocked_from_marriage = no
							NOT = {
								root.ruler_or_regent ?= {
									is_same_gender = PREV
								}
							}
						}
						save_scope_as = target_character3
					}
				}
				else = {
					prev = {
						if = {
							limit = {
								root.ruler_or_regent ?= {
									is_female = no
								}
							}
							create_character = {
								estate = estate_type:nobles_estate
								dynasty = ruler_or_regent.dynasty
								father = scope:target_character2
								female = yes
								age = 20
								save_scope_as = target_character3
							}
						}
						else = {
							create_character = {
								estate = estate_type:nobles_estate
								dynasty = ruler_or_regent.dynasty
								father = scope:target_character2
								female = no
								age = 20
								save_scope_as = target_character3
							}
						}
					}
				}
			}
		}
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_lit.5.a

		historical_option = yes

		add_government_power = government_power_extreme_bonus

		hidden_effect = {
			set_variable = accepted_marriage_variable
		}
		custom_tooltip = lit_should_poland_accept_tt
	}

	option = {
		name = flavor_lit.5.b

		add_government_power = government_power_extreme_penalty
		c:POL = {
			add_casus_belli = {
				target = ROOT
				type = casus_belli:cb_claim_throne
				years = 10
			}
		}
	}

	after = {
		c:POL = { trigger_event_non_silently = flavor_lit.11 }
	}
}
```