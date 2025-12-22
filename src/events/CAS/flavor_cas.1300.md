## flavor_cas.1300 布尔戈斯法

**时间范围**：1500.1.1 - 1540.1.1（每月 2% 概率）

**触发条件**：
*   拥有至少一个首都位于美洲大陆的附庸国。
*   已启用 `civil_law_policy`（民法政策）。

**关键效果**：
*   **选项 A (flavor_cas.1300.a) - 历史选项**
    *   解锁并启用 `encomienda_system_policy`（委托监护制政策）。
    *   解锁并启用 `laws_of_burgos`（布尔戈斯法政策）。
    *   为所有 `colonial_nation`（殖民领）类型的附庸国解锁并启用 `laws_of_burgos` 政策。
    *   增加 `clergy_estate`（神职人员阶层）的阶层满意度（小幅增益）。
*   **选项 B (flavor_cas.1300.b)**
    *   增加少量威望。
    *   解锁 `encomienda_system_policy`（委托监护制政策）。
    *   降低 `clergy_estate`（神职人员阶层）的阶层满意度（小幅减益）。

**背景介绍**：
随着西班牙在美洲的殖民扩张，殖民者对原住民的残酷剥削引发了国内人道主义者和教会人士的担忧。1512年，在布尔戈斯召开的一系列会议中，西班牙王室颁布了《布尔戈斯法》，旨在规范殖民地的委托监护制，承认原住民为自由人，并试图限制对他们的虐待。该事件反映了西班牙帝国在早期殖民统治中，面对经济利益、宗教使命与人道主义考量之间的复杂平衡与立法尝试。

**完整事件代码**：
```txt
flavor_cas.1300 = { #Law of Burgos
	type = country_event
	title = flavor_cas.1300.title
	desc = flavor_cas.1300.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		from = 1500.1.1
		to = 1540.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:slaves   background = pop_type:slaves }

		set_variable = { name = laws_of_burgos_happened value = 1 }
	}

	trigger = {
		any_subject = {
			capital.continent = continent:america
		}
		has_policy = civil_law_policy
	}

	option = {
		name = flavor_cas.1300.a
		custom_tooltip = flavor_cas.1300.a.tt
		historical_option = yes

		unlock_policy_effect = { type = encomienda_system_policy }
		add_policy = policy:encomienda_system_policy
		unlock_policy_effect = { type = laws_of_burgos }
		add_policy = policy:laws_of_burgos
		hidden_effect = {
			every_subject = {
				limit = {
					is_subject_type = colonial_nation
				}
				hidden_effect = { unlock_policy_effect = { type = laws_of_burgos } }
				add_policy = policy:laws_of_burgos
			}
		}
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}
	option = {
		name = flavor_cas.1300.b

		add_prestige = prestige_weak_bonus
		unlock_policy_effect = { type = encomienda_system_policy }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}
}
```