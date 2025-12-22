## flavor_por.34 科英布拉大学迁移

**时间范围**：1338.1.1 - 1340.1.1（每月 20% 概率触发）

**触发条件**：
- 拥有里斯本（Lisbon）和科英布拉（Coimbra）地区。
- 科英布拉地区已建造大学（`building_type:university`）。
- 里斯本地区是首都。
- 国家拥有统治者。

**关键效果**：
- **选项 A**：执行 `flavor_por.34.a`。添加政策 `policy:por_estudo_in_lisbon`。
- **选项 B**：执行 `flavor_por.34.b`。添加政策 `policy:por_estudo_in_coimbra`。

**背景介绍**：
该事件模拟了葡萄牙王国在14世纪早期关于高等教育机构选址的决策。科英布拉大学最初由国王迪尼斯一世（Dinis I）建立，是葡萄牙最古老的大学之一。随着里斯本作为政治和经济中心的地位日益凸显，王国面临是否将大学从科英布拉迁至首都的抉择。这一决定不仅关乎教育资源的分配，也反映了中央集权与文化传统之间的权衡。

**完整事件代码**：
```txt
flavor_por.34 = { # Transferring the University of Coimbra
	type = country_event
	title = flavor_por.34.title
	desc = flavor_por.34.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POR
		from = 1338.1.1
		to = 1340.1.1
		monthly_chance = 20
	}

	trigger = {
		owns = location:lisbon
		owns = location:coimbra
		location:coimbra = {
			has_building = building_type:university
		}
		location:lisbon = {
			is_capital = yes
		}
		has_ruler = yes
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler = {
			save_scope_as = target_character
		}
		unlock_law_effect = {
			type = por_estudo_geral_law
		}

		location:coimbra = {
			save_scope_as = current_location
		}
		building_type:university = {
			save_scope_as = target_building_type
		}
		location:lisbon = {
			save_scope_as = target_location
		}

		character:por_dinis_i_portugal = {
			save_scope_as = founder_of_university
		}
	}

	option = {
		name = flavor_por.34.a

		add_policy = policy:por_estudo_in_lisbon
	}

	option = {
		name = flavor_por.34.b

		add_policy = policy:por_estudo_in_coimbra
	}
}
```