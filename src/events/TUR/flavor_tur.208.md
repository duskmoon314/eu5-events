## [flavor_tur.208] 奥斯曼法典改革

**时间范围**：1600.1.1 - 1700.1.1（每月 2% 概率）

**触发条件**：
- 国家为 **TUR**（奥斯曼帝国）。
- 统治者或摄政拥有特质 **`lawgiver`**（立法者）。
- 国家已拥有进步 **`lawcode_of_suleiman`**（苏莱曼法典）。
- 国家等级为 **`country_rank:rank_empire`**（帝国）。

**关键效果**：
- **选项 A** (`flavor_tur.208.a`)：
  - 若国家尚未拥有政策 **`tur_kanum_i_osmani`**，则添加该政策。
  - 设置变量 **`tur_modified_kanum_policy`**（提示文本：`tur_change_tur_kanum_policy_to_give_values_weighted_by_crown_power`）。
  - 增加 **`stability_mild_penalty`**（轻微稳定度惩罚）。

- **选项 B** (`flavor_tur.208.b`)：
  - 改变社会价值观：**`outward_vs_inward`**（外向 vs 内向）向 **`societal_value_minor_move_to_left`**（轻微向左移动）调整。
  - 增加 **`stability_mild_bonus`**（轻微稳定度奖励）。

**背景介绍**：
在17世纪，奥斯曼帝国面临着法律体系现代化的压力。随着帝国疆域的扩张和内部管理的复杂化，传统的苏莱曼法典（Kanun-i Osmani）已难以适应新的行政与司法需求。此事件模拟了帝国统治精英，特别是拥有立法者特质的统治者，在继承苏莱曼一世法律遗产的基础上，推动法典系统化改革的历史进程。改革可能涉及对现有政策的强化，或引导社会价值观的转向，反映了帝国在维持传统与适应变革之间的抉择。

**完整事件代码**：
```pdx
flavor_tur.208 = {
	type = country_event
	title = flavor_tur.208.title
	desc = flavor_tur.208.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1600.1.1
		to = 1700.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		ruler_or_regent ?= {
			has_trait = lawgiver
		}

		has_advance = lawcode_of_suleiman

		country_rank = country_rank:rank_empire
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tur.208.a

		if = {
			limit = {
				NOT = {
					has_policy = tur_kanum_i_osmani
				}
			}
			add_policy = policy:tur_kanum_i_osmani
		}

		custom_tooltip = {
			text = tur_change_tur_kanum_policy_to_give_values_weighted_by_crown_power
			set_variable = tur_modified_kanum_policy
		}

		add_stability = stability_mild_penalty
	}

	option = {
		name = flavor_tur.208.b

		change_societal_value = {
			type = outward_vs_inward
			value = societal_value_minor_move_to_left
		}

		add_stability = stability_mild_bonus
	}
}
```