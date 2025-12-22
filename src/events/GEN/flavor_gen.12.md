## flavor_gen.12 热那亚海军改革

**时间范围**：1540.1.1 - 1699.1.1（每月 5% 概率）

**触发条件**：
- 事件所属国家为热那亚（GEN）。
- 事件所属国家的政府类型为共和国（government_type:republic）。
- 意大利地区（region:italy_region）内，至少存在一个省份满足以下任一条件：
  - 法国（c:FRA）国家存在，且该省份的拥有者是法国。
  - 卡斯蒂利亚（c:CAS）国家存在，且该省份的拥有者是卡斯蒂利亚。

**关键效果**：
- **选项 A（历史选项）**：
  - 法国（c:FRA）对热那亚（事件所属国）增加“gen_andrea_doria_reform”观点的修正。
  - 热那亚获得少量威望加成（prestige_weak_bonus）。
- **选项 B**：
  - 卡斯蒂利亚（c:CAS）对热那亚（事件所属国）增加“gen_andrea_doria_reform”观点的修正。
  - 热那亚获得温和的宗教影响力加成（religious_influence_mild_bonus）。

**背景介绍**：
该事件模拟了16至17世纪，热那亚共和国在意大利地区面临法国或西班牙（卡斯蒂利亚）势力存在时的外交抉择。历史上，热那亚著名的海军将领安德烈亚·多里亚曾进行海军改革，并周旋于欧洲大国之间以维护共和国的利益。此事件可能反映了热那亚通过改革或外交手段，争取某一强权支持以巩固自身地位的情景。

**完整事件代码**：
```eu5
flavor_gen.12 = {
	type = country_event
	fire_only_once = yes
	title = flavor_gen.12.title
	desc = flavor_gen.12.desc
	
	dynamic_historical_event = {
		tag = GEN
		from = 1540.1.1
		to = 1699.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = exterior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}
	
	trigger = {
		government_type = government_type:republic
		region:italy_region = {
			any_location_in_region = {
				OR = {
					AND = {
						country_exists = c:FRA
						owner ?= c:FRA
					}
					AND = {
						country_exists = c:CAS
						owner ?= c:CAS
					}
				}
			}
			
		}
	}

	option = {
		name = flavor_gen.12.a
		historical_option = yes
		c:FRA = {
			add_opinion = { target = root modifier = gen_andrea_doria_reform }
		}
		add_prestige = prestige_weak_bonus
	}
	option = {
		name = flavor_gen.12.b
		c:CAS = {
			add_opinion = { target = root modifier = gen_andrea_doria_reform }
		}
		add_religious_influence = religious_influence_mild_bonus
	}
}
```