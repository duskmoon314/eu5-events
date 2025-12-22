## [flavor_chi.57] 军事改革

**时间范围**：1384.1.1 - 1450.1.1（每月 10% 概率）

**触发条件**：
- 当前国家统治者军事能力 `mil` ≥ 90。
- 当前国家是国际组织“中华”（`middle_kingdom`）的领导者。
- 该国际组织尚未解锁名为“军事考核”（`military_examination`）的政策。

**关键效果**：
- **选项 A** (`flavor_chi.57.a`)：
  - 获得少量陆军传统增益（`army_tradition_mild_bonus`）。
  - 为“中华”国际组织解锁并添加“军事考核”政策（`policy:military_examination`）。
- **选项 B** (`flavor_chi.57.b`)：
  - 社会价值观“好战 vs 安抚”（`belligerent_vs_conciliatory`）向左（好战方向）发生小幅移动（`societal_value_minor_move_to_left`）。
  - 获得少量稳定度增益（`stability_mild_bonus`）。

**背景介绍**：
在明朝初期，随着国家统一与政权稳固，军事制度的改革与强化成为重要议题。一位具有杰出军事才能的统治者，在领导中华体系时，面临着如何提升军队战斗力与专业化水平的抉择。是推行严格的军事考核制度以选拔将才，还是通过调整国家整体战略倾向来巩固内部稳定，成为影响未来军事发展路径的关键决策。

**完整事件代码**：
```pdx
flavor_chi.57 = {
	type = country_event
	title = flavor_chi.57.title
	desc = flavor_chi.57.desc

	trigger = {
		ruler ?= {
			mil >= 90
		}
		international_organization:middle_kingdom ?= {
			leader_country = root
			NOT = {
				international_organization_has_unlocked_policy_trigger = { type = military_examination }
			}
		}
	}

	illustration_tags = {
		10 = exterior
		10 = regular
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1384.1.1
		to = 1450.1.1
		monthly_chance = 10
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_chi.57.a

		add_army_tradition = army_tradition_mild_bonus
		international_organization:middle_kingdom = {
			international_organization_unlock_policy_effect = {
				type = military_examination
			}
			add_policy_to_international_organization = policy:military_examination
		}
	}

	option = {
		name = flavor_chi.57.b

		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_minor_move_to_left
		}

		add_stability = stability_mild_bonus
	}
}
```