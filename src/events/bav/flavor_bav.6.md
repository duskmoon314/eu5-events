## flavor_bav.6 支持哈布斯堡皇帝？

**时间范围**：1400.1.1 - 1500.1.1，每月 2% 概率触发

**触发条件**：
- 本国拥有君主。
- 本国君主属于维特尔斯巴赫王朝（`dynasty:wittelsbach_dynasty`）。
- 本国不是附庸国。
- 神圣罗马帝国（`international_organization:hre`）的领袖国家是奥地利（`c:HAB`）。
- 奥地利（`c:HAB`）拥有君主，且其君主属于哈布斯堡王朝（`dynasty:habsburg_dynasty`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 奥地利（`c:HAB`）对本国增加观点修正 `bav_reconcile_habsburg`。
  - 本国获得国家修正 `competent_diplomacy`，持续 10 年（模式为叠加并延长）。
- **选项 B**：
  - 奥地利（`c:HAB`）对本国增加观点修正 `bav_against_habsburg`。
  - 本国的社会价值观 `belligerent_vs_conciliatory` 向左侧（好战方向）发生较大幅度移动。

**背景介绍**：
在15世纪，神圣罗马帝国内部权力格局复杂。作为维特尔斯巴赫王朝统治下的巴伐利亚，面对由哈布斯堡王朝主导的帝国中央权威，面临着重要的外交抉择：是选择支持哈布斯堡皇帝以换取稳定与利益，还是采取更为对抗的立场以维护或扩大自身的独立性与影响力。这一事件反映了当时德意志诸侯与帝国皇帝之间微妙的权力平衡关系。

**完整事件代码**：
```pdx
flavor_bav.6 = { #Support the Habsburg Emperor?
	hide_portraits = yes
	type = country_event
	title = flavor_bav.6.title
	desc = flavor_bav.6.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = UBV
		from = 1400.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_ruler
		}
		c:HAB = {
			ruler = {
				save_scope_as = hre_ruler
			}
		}
	}

	trigger = {
		has_ruler = yes
		ruler.dynasty = dynasty:wittelsbach_dynasty
		is_subject = no
		international_organization:hre.leader_country = c:HAB
		c:HAB = {
			has_ruler = yes
			ruler.dynasty = dynasty:habsburg_dynasty
		}
	}

	option = {
		name = flavor_bav.6.a
		historical_option = yes

		c:HAB = {
			add_opinion = { target = root modifier = bav_reconcile_habsburg }
		}
		add_country_modifier = {
			modifier = competent_diplomacy
			years = 10
			mode = add_and_extend
		}
	}

	option = {
		name = flavor_bav.6.b

		c:HAB = {
			add_opinion = { target = root modifier = bav_against_habsburg }
		}
		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_large_move_to_left
		}
	}
}
```