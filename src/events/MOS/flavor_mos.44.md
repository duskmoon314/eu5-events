## flavor_mos.44 莫斯科公国的抉择

**时间范围**：1460.1.1 - 1500.1.1，每月 5% 概率触发

**触发条件**：
- 完全控制 `west_novgorod_area` 和 `east_novgorod_area` 地区。
- 诺夫哥罗德共和国 (`NOV`) 已不存在。
- 至少有一个邻国的国教为天主教。
- 满足以下条件之一：
  - 莫斯科公国 (`MOS`) 或俄罗斯 (`RUS`) 在国际组织 `tatar_yoke` 中拥有 `special_status:tatar_tax_collector` 的特殊地位。
  - 国家等级为王国 (`country_rank:rank_kingdom`)。
- 国家宗教为东正教 (`religion:orthodox`)。

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_mos.44.a`
  - 推动国家政策倾向孤立主义 (`nudge_towards_isolationism = yes`)。
  - 为国家添加持续10年的 `territorial_aggrandizement` 修正，模式为叠加与延长 (`mode = add_and_extend`)。
  - AI 选择权重因子为 1。
- **选项 B**：
  - 名称：`flavor_mos.44.b`
  - 推动国家政策倾向开放主义 (`nudge_towards_openness = yes`)。
  - 为国家添加持续10年的 `curtailed_ambitions` 修正，模式为叠加与延长 (`mode = add_and_extend`)。
  - AI 选择权重因子为 0.5。

**背景介绍**：
在15世纪下半叶，莫斯科公国在摆脱蒙古鞑靼人统治、统一罗斯诸国的进程中，面临着关键的战略抉择。随着诺夫哥罗德等关键地区的并入以及与天主教邻国（如立陶宛）的接触，莫斯科的统治者需要决定国家未来的发展方向：是向内巩固，强化中央集权与东正教传统；还是向外开放，吸收外部影响并拓展国际联系。这一选择将深刻影响莫斯科公国乃至未来俄罗斯的国家性格与扩张路径。

**完整事件代码**：
```pdx
flavor_mos.44 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_mos.44.title
	desc = flavor_mos.44.desc

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1460.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {

		own_entire_area = area:west_novgorod_area
		own_entire_area = area:east_novgorod_area

		NOT = { country_exists = c:NOV }

		any_neighbor_country = {
			dominant_religion = religion:catholic
		}

		OR = {
			international_organization:tatar_yoke = {
				country_has_special_status = {
					type = special_status:tatar_tax_collector
					country = root
				}
			}
			country_rank = country_rank:rank_kingdom
		}

		religion = religion:orthodox

	}

	immediate = {

		location:moscow = {
			save_scope_as = target_location
		}

		ruler ?= {
			save_scope_as = target_character
		}

		root = { save_scope_as = target_root_country }

		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mos.44.a
		historical_option = yes

		nudge_towards_isolationism = yes

		add_country_modifier = {
			modifier = territorial_aggrandizement
			years = 10
			mode = add_and_extend
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.44.b

		nudge_towards_openness = yes

		add_country_modifier = {
			modifier = curtailed_ambitions
			years = 10
			mode = add_and_extend
		}

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.44.historical_info

}
```