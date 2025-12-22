## [flavor_usa.16] 建立国家铸币厂

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**  
- 当前国家处于“殖民革命”局势（`is_situation_active = situation:colonial_revolution`）。
- 国家主流文化属于不列颠文化组（`culture_group:british_group`）。
- 国家不是附庸国（`is_subject = no`）。
- 国家首都存在（`exists = capital`）。
- 首都位于东海岸地区（`region:east_coast_region`）。

**关键效果**  
- **选项 A**（`flavor_usa.16.a`）：在首都（`target_location`）建造一座“美国国家铸币厂”建筑（`building_type:usa_national_mint`）。
- **选项 B**（`flavor_usa.16.b`）：将社会价值观“资本经济 vs 传统经济”（`capital_economy_vs_traditional_economy`）向右移动一格（`societal_value_move_to_right`）。

**背景介绍**  
在殖民革命时期，新兴的美国面临着建立独立经济体系的关键挑战。其中，统一的货币铸造与发行是国家主权和经济自主的重要象征。此事件反映了建国初期关于是否集中资源建立国家铸币厂，还是优先推动社会经济价值观向资本经济转型的决策。

**完整事件代码**
```pdx
flavor_usa.16 = {
	type = country_event
	title = flavor_usa.16.title
	desc = flavor_usa.16.desc
	
	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		capital = {
			save_scope_as = target_location
		}
	}

	trigger = {
		is_situation_active = situation:colonial_revolution
		culture = {
			has_culture_group = culture_group:british_group
		}
		is_subject = no
		exists = capital
		capital.region = region:east_coast_region
	}

	option = {
		name = flavor_usa.16.a

		scope:target_location = {
			construct_building = {
				building_type = building_type:usa_national_mint
			}
		}
	}
	option = {
		name = flavor_usa.16.b

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_right }
	}
}
```