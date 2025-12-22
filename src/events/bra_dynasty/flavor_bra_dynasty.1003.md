## flavor_bra_dynasty.1003 伪瓦尔德马事件

**时间范围**：无明确起止日期（`from`/`to`），事件在满足触发条件后持续有效。

**触发概率**：无 `monthly_chance` 字段，事件为条件触发型，非月度概率事件。

**触发条件**：
- 角色 `false_waldemar` 存在。
- 角色 `false_waldemar` 存活。

**关键效果**：
- **选项 A**：
  - 国家稳定性遭受严重惩罚（`add_stability = stability_severe_penalty`）。
  - 如果皇帝所属国家属于维特尔斯巴赫王朝（`dynasty:wittelsbach_dynasty`），则该王朝的所有国家将对皇帝国家产生负面看法（`opinion_rejected_helping_wittelsbacher`）。
  - 如果皇帝所属国家属于阿斯坎尼王朝（`dynasty:askanier_dynasty`），则该王朝的所有国家将对皇帝国家产生负面看法（`opinion_rejected_helping_wittelsbacher_askanier`）。

**背景介绍**：
该事件围绕一个自称“瓦尔德马”的冒名者（伪瓦尔德马）出现而展开。在中世纪欧洲，宣称拥有合法头衔或身份的冒名顶替者并不罕见，他们往往能得到某些势力的支持，以挑战现有统治秩序。当这样一个冒名者出现在神圣罗马帝国的政治舞台上时，皇帝必须做出回应。拒绝承认或帮助他，可能会触怒那些与冒名者宣称的家族（如维特尔斯巴赫或阿斯坎尼王朝）有利益关联的诸侯，从而损害皇帝的政治声望与帝国稳定。

**完整事件代码**：
```txt
flavor_bra_dynasty.1003 = {
	type = country_event
	title = flavor_bra_dynasty.1003.title
	image = "gfx/interface/illustrations/international_organization_types/hre.dds"

	illustration_tags = {
		10 = exterior
		10 = armed
	}
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					scope:emperor_ruler = { is_alive = no }
				}
				desc = flavor_bra_dynasty.1003.desc.dead
			}
			triggered_desc = {
				trigger = {
					scope:emperor_ruler = { dynasty = dynasty:wittelsbach_dynasty }
				}
				desc = flavor_bra_dynasty.1003.desc.wittelsbach
			}
			triggered_desc = {
				trigger = {
					scope:emperor_ruler = { NOT = { dynasty = dynasty:wittelsbach_dynasty } }
				}
				desc = flavor_bra_dynasty.1003.desc
			}
		}
	}
	trigger = {
		exists = character:false_waldemar
		character:false_waldemar = { is_alive = yes }
	}
	immediate = {
		character:false_waldemar = { save_scope_as = target_character }
	}
	#These are bad news indeed...
	option = {
		name = flavor_bra_dynasty.1003.a
		add_stability = stability_severe_penalty
		custom_tooltip = {
			text = flavor_bra_dynasty.1003.a.tt
			dynasty:wittelsbach_dynasty ?= {
				every_country_in_dynasty = {
					add_opinion = {
						target = scope:emperor_country
						modifier = opinion_rejected_helping_wittelsbacher
					}
				}
			}
			dynasty:askanier_dynasty ?= {
				every_country_in_dynasty = {
					add_opinion = {
						target = scope:emperor_country
						modifier = opinion_rejected_helping_wittelsbacher_askanier
					}
				}
			}
		}
	}
}
```