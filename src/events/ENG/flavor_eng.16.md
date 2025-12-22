## flavor_eng.16 英格兰宗教转向

**时间范围**：1530.1.1 - 1600.1.1
**触发概率**：每月 5% 概率

**触发条件**：
- 教皇国（PAP）必须存在。
- 满足以下两组条件之一：
  1. **若卡斯蒂利亚（CAS）存在且相关**：
     - 卡斯蒂利亚的国教为天主教。
     - 英格兰（ENG）或大不列颠（GBR）的国教不是天主教，但属于基督教组。
     - 英格兰/大不列颠与卡斯蒂利亚处于共主邦联或有王室联姻关系。
     - 同时满足以下条件之一：
       - 英格兰/大不列颠的君主或摄政信仰天主教。
       - 英格兰/大不列颠的列强分数低于卡斯蒂利亚。
  2. **若西班牙（SPA）已成立且相关**：
     - 西班牙的国教为天主教。
     - 英格兰（ENG）或大不列颠（GBR）的国教不是天主教，但属于基督教组。
     - 英格兰/大不列颠与西班牙处于共主邦联或有王室联姻关系。
     - 同时满足以下条件之一：
       - 英格兰/大不列颠的君主或摄政信仰天主教。
       - 英格兰/大不列颠的列强分数低于西班牙。

**关键效果**：
- **选项 A (历史选项)**：
  - 将国家国教改为天主教。
  - 将君主及其家族的信仰改为天主教。
  - 卡斯蒂利亚（若存在）对英格兰/大不列颠获得“接受罗马至上”观点修正。
  - 教皇国（若存在）对英格兰/大不列颠获得“接受罗马至上”观点修正。
  - 国家稳定度遭受极端惩罚。
- **选项 B**：
  - 卡斯蒂利亚（若存在）对英格兰/大不列颠获得“英格兰容忍宗教自由”观点修正。
  - 教皇国（若存在）对英格兰/大不列颠获得“英格兰容忍宗教自由”观点修正。
  - 获得少量政府力量。

**背景介绍**：
该事件模拟了16世纪英格兰在宗教改革时期面临的重大抉择。在都铎王朝时期，英格兰与信奉天主教的卡斯蒂利亚（及后来的西班牙）以及教皇国关系密切，王室间常有联姻。面对国内新教势力的兴起和欧洲大陆天主教强国的压力，英格兰君主可能面临是否回归天主教信仰以巩固外交联盟、或坚持宗教独立路线的关键决策。这一选择将深刻影响其国内稳定、宗教格局以及与主要天主教国家的关系。

**完整事件代码**：
```plaintext
flavor_eng.16 = {
	type = country_event
	title = flavor_eng.16.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					ruler_or_regent ?= {
						religion = religion:catholic
					}
				}
				desc = flavor_eng.16.desc_catholic_ruler
			}
			triggered_desc = {
				trigger = {
					great_power_score < scope:target_country.great_power_score
				}
				desc = flavor_eng.16.desc_castilian_power
			}
		}
	}
	historical_info = flavor_eng.16.historical_info
	fire_only_once = yes

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1530.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = exterior
		10 = regular
	}

	trigger = {

		trigger_if = {		#If Castile is around and relevant to us
			limit = { country_exists = c:CAS }

			c:CAS ?= { religion = religion:catholic }
			religion != religion:catholic
			religion.group = religion_group:christian
			OR = {
				in_union_with = c:CAS
				has_royal_marriage_with = c:CAS
			}
			OR = {
				ruler_or_regent ?= {
					religion = religion:catholic
				}
				great_power_score < c:CAS.great_power_score
			}
		}
		trigger_else = {	#If they formed Spain and they are relevant to us
			tag_exists = SPA

			c:SPA ?= { religion = religion:catholic }
			religion != religion:catholic
			religion.group = religion_group:christian
			OR = {
				in_union_with = c:SPA
				has_royal_marriage_with = c:SPA
			}
			OR = {
				ruler_or_regent ?= {
					religion = religion:catholic
				}
				great_power_score < c:SPA.great_power_score
			}
		}
		country_exists = c:PAP
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		if = {
			limit = { country_exists = c:CAS }
			c:CAS = { save_scope_as = target_country }
		}
		else = {
			c:SPA = { save_scope_as = target_country }
		}
		religion = { save_scope_as = religion }

		ruler_or_regent ?= {
			save_scope_as = target_ruler
		}

	}

	option = {
		name = flavor_eng.16.a
		historical_option = yes

		change_religion = religion:catholic
		change_religion_for_ruler_and_family = { country = ROOT religion = religion:catholic }

		c:CAS = {
			add_opinion = {
				target = root
				modifier = accepted_supremacy_of_rome
			}
	 	}

		c:PAP ?= {
			add_opinion = {
				target = root
				modifier = accepted_supremacy_of_rome
			}
		}

		add_stability = stability_extreme_penalty

	}

	option = {
		name = flavor_eng.16.b

		c:CAS = {
			add_opinion = {
				target = root
				modifier = eng_tolerates_religious_freedom
			}
		}

		c:PAP ?= {
			add_opinion = {
				target = root
				modifier = eng_tolerates_religious_freedom
			}
		}

		add_government_power = government_power_mild_bonus

	}
}
```