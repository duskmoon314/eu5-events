## flavor_flo.2 皇帝谴责[ROOT.GetCountry.GetNameWithNoTooltip]的擢升

**时间范围**：1500.1.1 - 1600.1.1，每月 5% 概率

**触发条件**：
- 国家宗教为天主教。
- 国家不是神圣罗马帝国皇帝。
- 满足以下两组条件之一：
  1. **条件组 A**：
     - 教宗国（PAP）对本国的好感度 > 50。
     - 神圣罗马帝国皇帝对本国的好感度 < 70。
     - 政府类型为君主制。
     - 非农村省份数量 < 6。
  2. **条件组 B**：
     - 拥有政府改革“王朝领主制”。
     - 完全拥有托斯卡纳地区。

**关键效果**：
- **选项 A (历史选项)**：
  - 神圣罗马帝国皇帝对本国添加“皇帝拒绝托斯卡纳”好感度修正。
  - 教宗国对本国添加“教宗拒绝托斯卡纳”好感度修正。
  - 如果当前政府类型是共和制，则将其改为君主制。
  - 增加少量威望。
  - 在200至1000天后，静默触发事件 `flavor_flo.3`。
- **选项 B**：
  - 增加少量威望惩罚。
  - 神圣罗马帝国皇帝对本国添加“皇帝对托斯卡纳让步”好感度修正。
  - 教宗国对本国添加“教宗对托斯卡纳让步”好感度修正。

**背景介绍**：
在文艺复兴时期的意大利，托斯卡纳地区的政治地位提升（例如从共和国擢升为公国或获得更高头衔）常常需要得到神圣罗马帝国皇帝和罗马教宗的认可。这一事件模拟了当托斯卡纳的统治者（如佛罗伦萨或托斯卡纳）试图提升自身地位时，可能面临来自皇帝和教廷的反对或谴责，迫使统治者必须在坚持主张或屈服妥协之间做出选择。

**完整事件代码**：
```pdx
flavor_flo.2 = { #The Emperor Condemns [ROOT.GetCountry.GetNameWithNoTooltip]'s Elevation
	hide_portraits = yes
	type = country_event
	title = flavor_flo.2.title
	desc = flavor_flo.2.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = FLO
		tag = TUS
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {
		religion = religion:catholic
		NOT = { international_organization:hre.leader_country = root }
		OR = {
			AND = {
				c:PAP = { opinion = { target = prev value > 50 } }
				international_organization:hre.leader_country = { opinion = { target = prev value < 70 } }
				government_type = government_type:monarchy
				num_of_non_rural < 6
			}
			AND = {
				has_reform = government_reform:dynastic_signoria_reform
				own_entire_area = area:tuscany_area
			}
		}

	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		international_organization:hre.leader_country.ruler = {
			save_scope_as = target_emperor
		}
	}

	option = {
		name = flavor_flo.2.a
		international_organization:hre.leader_country = {
			add_opinion = { target = c:FLO modifier = opinion_emperor_tus_refused }
		}
		c:PAP = {
			add_opinion = { target = c:FLO modifier = opinion_papal_tus_refused }
		}
		if = {
			limit = { government_type = government_type:republic }
			change_government_type = government_type:monarchy
		}
		add_prestige = prestige_weak_bonus
		trigger_event_silently = { id = flavor_flo.3  days = { 200 1000 } }
		historical_option = yes
	}
	option = {
		name = flavor_flo.2.b
		add_prestige = prestige_mild_penalty

		international_organization:hre.leader_country = {
			add_opinion = { target = c:FLO modifier = opinion_emperor_tus_yielded }
		}
		c:PAP = {
			add_opinion = { target = c:FLO modifier = opinion_papal_tus_yielded }
		}
	}
}
```