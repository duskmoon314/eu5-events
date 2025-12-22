## flavor_mam.28 马穆鲁克军事改革

**时间范围**：1345.1.1 - 1380.1.1（每月 1% 概率）
**触发条件**：
- 国家处于和平状态（`at_war = no`）
- 已采用“马穆鲁克政府”改革（`has_reform = government_reform:mamluk_government`）
- 尚未实施“阿吉纳德·哈勒卡”政策（`NOT = { has_policy = ajnad_al_halqa }`）

**关键效果**：
- **选项 A** (`flavor_mam.28.a`)：
  - 实施“阿吉纳德·哈勒卡”政策（`add_policy = policy:ajnad_al_halqa`）
  - 增加稳定度，数值为基础惩罚值乘以（1 + 政策变更成本修正）
  - 大幅增加陆军传统（`add_army_tradition = army_tradition_extreme_bonus`）
- **选项 B** (`flavor_mam.28.b`)：
  - 每年减少人力，数值为（1 + 当前人力/5）的负值
  - 大幅减少政府点数（`add_government_power = government_power_ultimate_penalty`）

**背景介绍**：
在14世纪中叶，马穆鲁克苏丹国面临如何维持其军事精英阶层“马穆鲁克”的战斗力与忠诚度的挑战。传统的军事采邑制度（伊克塔）随着时间推移逐渐失效，部分军事阶层（阿吉纳德）开始寻求更稳定的收入来源和土地所有权，这削弱了中央对军队的直接控制。本事件反映了苏丹政府试图通过引入“阿吉纳德·哈勒卡”政策来重组军事体系，旨在重新巩固中央权威、确保军队的战斗力，但改革也可能引发既得利益者的抵制并消耗大量行政资源。

**完整事件代码**：
```pdx
flavor_mam.28 = {
	hide_portraits = yes
	type = country_event
	title = flavor_mam.28.title
	desc = flavor_mam.28.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAM
		from = 1345.1.1
		to = 1380.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	trigger = {
		at_war = no
		has_reform = government_reform:mamluk_government
		NOT = { has_policy = ajnad_al_halqa }
	}

	immediate = {
		ruler_or_regent ?= { save_scope_as = target_character }
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}

	option = {
		name = flavor_mam.28.a
		add_policy = policy:ajnad_al_halqa
		add_stability = {
			value = stability_ultimate_penalty
			multiply = {
				value = {
					add = 1
					add = root.modifier:change_policy_cost_modifier
				}
			}
		}
		add_army_tradition = army_tradition_extreme_bonus
	}

	option = {
		name = flavor_mam.28.b

		add_yearly_manpower = {
			value = 1
			add = {
				value = manpower
				divide = 5
			}
			multiply = -1
		}
		add_government_power = government_power_ultimate_penalty
	}
}
```