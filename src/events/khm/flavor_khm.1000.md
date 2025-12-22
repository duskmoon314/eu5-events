## flavor_khm.1000 吴哥灌溉系统的维护

**时间范围**：1340.1.1 - 1360.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有 `angkor` 地区。
- `angkor` 地区拥有建筑 `khmer_baray`。

**关键效果**：
- **选项 A (历史选项)**：
  - `angkor` 地区：`change_prosperity = prosperity_mild_penalty` (繁荣度轻微惩罚)。
  - 国家：`add_legitimacy = legitimacy_mild_penalty` (正统性轻微惩罚)。
  - 国家：`set_variable = khm_baray_in_disrepair` (设置变量 `khm_baray_in_disrepair`)。
- **选项 B**：
  - 国家：`change_gold_effect = { scale = -4 }` (金币减少，规模为 -4)。
  - 国家：`add_legitimacy = legitimacy_mild_bonus` (正统性轻微增益)。

**背景介绍**：
该事件反映了14世纪中叶高棉帝国面临的挑战。吴哥庞大的灌溉系统（Baray）是其农业和城市文明的核心，但维护成本高昂。随着帝国中心可能南迁，以及资源分配的变化，统治者面临着艰难抉择：是投入巨资维护这一古老但至关重要的基础设施，还是任由其逐渐失修，将资源用于其他方面。事件中的两个选项正体现了这种在传统维护与国家财政、合法性之间的权衡。

**完整事件代码**：
```pdxscript
flavor_khm.1000 = { #Maintenance of the Angkor Irrigation
	type = country_event
	title = flavor_khm.1000.title
	desc = flavor_khm.1000.desc
	

	fire_only_once = yes

	dynamic_historical_event = {
		tag = KHM
		from = 1340.1.1 
		to = 1360.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }

		location:angkor = {
			save_scope_as = target_location
		}
		character:khm_trasak_paem ?= {
			save_scope_as = target_old_ruler
		}
	}

	trigger = {
		owns = location:angkor
		location:angkor = {
			has_building = building_type:khmer_baray
		}
	}

	option = {
		name = flavor_khm.1000.a
		historical_option = yes

		location:angkor = {
			change_prosperity = prosperity_mild_penalty
		}
		add_legitimacy = legitimacy_mild_penalty
		set_variable = khm_baray_in_disrepair
	}

	option = {
		name = flavor_khm.1000.b

		change_gold_effect = { scale = -4 }
		add_legitimacy = legitimacy_mild_bonus
	}
}
```