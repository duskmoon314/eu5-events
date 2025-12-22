## [flavor_wittelsbach_house_union.6] 维特尔斯巴赫家族联合

**时间范围**：1400.1.1 - 1837.1.1（每月 2.5% 概率）

**触发条件**：
- 国家拥有统治者。
- 统治者的王朝为 `wittelsbach_dynasty`。
- 国家自身**不**拥有神圣罗马帝国（HRE）的选帝侯特殊地位。
- 巴伐利亚（BAV）是当前国家的附属国。
- 巴伐利亚（BAV）拥有神圣罗马帝国（HRE）的选帝侯特殊地位。
- 存在全局变量 `wittelsbach_treaty_pavia_yes`。

**关键效果**：
- **选项 A** (`flavor_wittelsbach_house_union.6.a`)：
  - 神圣罗马帝国（HRE）移除巴伐利亚（BAV）的选帝侯特殊地位。
  - 神圣罗马帝国（HRE）授予普法尔茨（PAL）选帝侯特殊地位。

**背景介绍**：
此事件模拟了维特尔斯巴赫家族内部权力与地位的转移。当家族的一个分支（如普法尔茨）控制了另一个拥有神圣罗马帝国选帝侯地位的家族分支（如巴伐利亚）时，根据某些历史协定（如帕维亚条约），选帝侯的头衔可能会在家族内部进行转移。这反映了中世纪和近代早期神圣罗马帝国内部诸侯国之间复杂的王朝政治与法律安排。

**完整事件代码**：
```txt
flavor_wittelsbach_house_union.6 = { 
	hide_portraits = yes
	type = country_event
	title = flavor_wittelsbach_house_union.6.title
	desc = flavor_wittelsbach_house_union.6.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = PAL
		from = 1400.1.1
		to = 1837.1.1
		monthly_chance = 2.5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	trigger = {
		has_ruler = yes
		ruler.dynasty ?= dynasty:wittelsbach_dynasty
		NOT = {
			has_special_status_in_international_organization = {
				type = special_status:elector
				international_organization = international_organization:hre
			}
		}
		c:BAV = {
			is_subject_of = root
			has_special_status_in_international_organization = {
				type = special_status:elector
				international_organization = international_organization:hre
			}
		}
		has_global_variable = wittelsbach_treaty_pavia_yes
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		save_scope_as = palatine_country
		ruler ?= { save_scope_as = palatine_ruler }
		c:BAV = {
			save_scope_as = bavaria_country
			ruler ?= { save_scope_as = bavaria_ruler }
		}
	}

	option = {
		name = flavor_wittelsbach_house_union.6.a

		international_organization:hre = {
			international_organization_remove_special_status = {
				type = special_status:elector
				country = c:BAV
			}
		}
		international_organization:hre = {
			international_organization_add_special_status = {
				type = special_status:elector
				country = c:PAL
			}
		}
	}
}
```