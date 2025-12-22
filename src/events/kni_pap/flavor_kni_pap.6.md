## flavor_kni_pap.6 骑士团与教廷关系

**时间范围**：未指定具体日期范围（代码中未包含 `from` 和 `to` 字段）。触发概率未指定（代码中未包含 `monthly_chance` 字段）。

**触发条件**：
- 事件触发依赖于国家是否拥有特定的变量。具体条件在事件选项的 `trigger` 中体现：
    - 选项A：需要国家拥有变量 `kni_accept`。
    - 选项B：需要国家拥有变量 `kni_deny`。

**关键效果**：
- **选项A (flavor_kni_pap.6.a)**：
    - 触发条件：国家拥有变量 `kni_accept`。
    - 效果：
        - 增加宗教影响力（`add_religious_influence_if_valid`），数值为 10。
        - 增加陆军传统（`add_army_tradition`），幅度为轻度增益（`army_tradition_mild_bonus`）。
- **选项B (flavor_kni_pap.6.b)**：
    - 触发条件：国家拥有变量 `kni_deny`。
    - 效果：
        - 减少威望（`add_prestige`），幅度为轻度惩罚（`prestige_mild_penalty`）。
- **事件后处理**：无论选择哪个选项，事件结束后都会清除对应的变量（`kni_accept` 或 `kni_deny`）。

**背景介绍**：
此事件涉及一个军事修会（骑士团）与教廷之间的互动。事件描述会根据国家之前的选择（表现为持有 `kni_accept` 或 `kni_deny` 变量）而动态变化，可能反映了骑士团在寻求教廷认可、支持或调解内部事务时的不同结果。接受教廷的提议可能巩固其宗教合法性并提升军事声望，而拒绝则可能损害其声誉。

**完整事件代码**：
```plaintext
flavor_kni_pap.6 = { 
	type = country_event
	title = flavor_kni_pap.6.title
	desc = {
		first_valid = {
			triggered_desc = {
				desc = flavor_kni_pap.6.desc_accept
		
				trigger = {
					has_variable = kni_accept
				}
			}
			triggered_desc = {
				desc = flavor_kni_pap.6.desc_deny
		
				trigger = {
					has_variable = kni_deny
				}
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_kni_pap.6.a

		trigger = {
			has_variable = kni_accept
		}

		add_religious_influence_if_valid = { 
			VALUE = 10
		}
		add_army_tradition = army_tradition_mild_bonus
	}
	option = {
		name = flavor_kni_pap.6.b

		trigger = {
			has_variable = kni_deny
		}

		add_prestige = prestige_mild_penalty
	}

	after = {
		if = {
			limit = {
				has_variable = kni_accept
			}
			remove_variable = kni_accept
		}
		if = {
			limit = {
				has_variable = kni_deny
			}
			remove_variable = kni_deny
		}
	}
}
```