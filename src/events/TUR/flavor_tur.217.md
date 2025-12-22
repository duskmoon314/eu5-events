## flavor_tur.217 塞尔维亚东正教起义

**时间范围**：1590.1.1 - 1650.1.1 （每月 2% 概率）

**触发条件**：
*   国家宗教属于穆斯林宗教组。
*   完全拥有托普利察省、舒马迪亚省和布兰尼切沃省。
*   在上述三个省份中，东正教人口比例均超过 25%。

**关键效果**：
事件触发后，将创建一个名为“serb_uprising”的宗教（东正教）叛军。

*   **选项 A** (`flavor_tur.217.a`)：
    *   托普利察、舒马迪亚和布兰尼切沃三省中所有属于玩家控制的地区，其人口将获得“pop_satisfaction_ultimate_penalty”满意度惩罚，并改变其效忠对象，加入“serb_uprising”叛军。

*   **选项 B** (`flavor_tur.217.b`)：
    *   托普利察、舒马迪亚和布兰尼切沃三省中所有属于玩家控制的地区，其控制度将遭受“control_ultimate_penalty”惩罚。

**背景介绍**：
在16世纪末至17世纪中叶，奥斯曼帝国统治下的巴尔干地区，特别是塞尔维亚人聚居的省份，宗教矛盾与社会不满逐渐累积。当地占相当比例的东正教人口，在穆斯林统治下可能因宗教差异、经济压迫或自治诉求而爆发反抗。此事件模拟了在特定条件下，这些地区可能发生的以东正教信仰为旗帜的塞尔维亚人起义，迫使奥斯曼统治者面临地方失控或人口叛离的艰难抉择。

**完整事件代码**：
```pdx
flavor_tur.217 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.217.title
	desc = flavor_tur.217.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1590.1.1
		to = 1650.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		religion.group = religion_group:muslim
		own_entire_province = province_definition:toplica_province
		own_entire_province = province_definition:sumadija_province
		own_entire_province = province_definition:branicevo_province
		province:toplica_province = {
			"religion_percentage(religion:orthodox)" > 0.25
		}
		province:sumadija_province = {
			"religion_percentage(religion:orthodox)" > 0.25
		}
		province:branicevo_province = {
			"religion_percentage(religion:orthodox)" > 0.25
		}
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		create_rebel = {
			category = religious
			religion = religion:orthodox
			name = serb_uprising
			save_scope_as = serb_uprising
		}
	}

	option = {
		name = flavor_tur.217.a

		custom_tooltip = {
			text = tur_all_of_specified_locations_join_rebellion_tt
			province_definition:toplica_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					every_pop = {
						limit = {
							owner ?= root
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:serb_uprising
					}
				}
			}
			province_definition:sumadija_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					every_pop = {
						limit = {
							owner ?= root
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:serb_uprising
					}
				}
			}
			province_definition:branicevo_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					every_pop = {
						limit = {
							owner ?= root
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:serb_uprising
					}
				}
			}
		}
	}

	option = {
		name = flavor_tur.217.b

		custom_tooltip = {
			text = tur_all_specified_locations_lose_control
			province_definition:toplica_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					change_control = control_ultimate_penalty
				}
			}
			province_definition:sumadija_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					change_control = control_ultimate_penalty
				}
			}
			province_definition:branicevo_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					change_control = control_ultimate_penalty
				}
			}
		}
	}
}
```