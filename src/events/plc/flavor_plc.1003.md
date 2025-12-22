## [flavor_plc.1003] 布列斯特联合

**时间范围**：无明确起止日期（事件由触发条件决定，非时间驱动）

**触发条件**：
- 国家拥有特权 `estate_privilege:plc_empower_orthodox_nobility`（即“赋予东正教贵族特权”）

**关键效果**：
- **选项 A**（名称对应 `flavor_plc.1003.a`）：
  - 增加宗教影响力（若有效）25点
  - 获得大量威望加成（`prestige_extreme_bonus`）
  - 若已创建国际组织（`target_io`），显示自定义提示 `plc_patriarchate_tt`
  - 否则显示自定义提示 `plc_patriarchate_tt_no_scope`
  - 显示自定义提示 `plc_revoked_privilege_will_destroy_io`（提示“撤销特权将摧毁该国际组织”）

**背景介绍**：
该事件模拟了波兰立陶宛联邦内东正教贵族获得特权后，可能推动建立自治东正教教区（如布列斯特联合）的历史进程。事件通过创建一个自治牧首区国际组织，反映了联邦内部宗教自治与政治妥协的尝试，旨在整合东正教社群，同时增强国家宗教影响力与威望。

**完整事件代码**：
```pdx
flavor_plc.1003 = {
	type = country_event
	title = flavor_plc.1003.title
	desc = flavor_plc.1003.desc
	historical_info = flavor_plc.1003.historical_info

	illustration_tags = {
		10 = interior
		10 = happy
	}

	trigger = {
		has_estate_privilege = estate_privilege:plc_empower_orthodox_nobility
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		set_variable = union_of_brest_flag
		create_international_organization = {
			type = international_organization_type:autocephalous_patriarchate
			add_country_to_international_organization = prev
			set_leader_country = prev
			set_variable = {
				name = seat
				value = location:kyiv
			}
			set_variable = catholic_patriarchate
			save_scope_as = target_io

			add_policy_to_international_organization = policy:dual_nature
			add_policy_to_international_organization = policy:byzantine_rites
		}
	}

	option = {
		name = flavor_plc.1003.a

		add_religious_influence_if_valid = {
			VALUE = 25
		}

		add_prestige = prestige_extreme_bonus

		if = {
			limit = {
				exists = scope:target_io
			}
			custom_tooltip = plc_patriarchate_tt
		}
		else = {
			custom_tooltip = plc_patriarchate_tt_no_scope
		}

		custom_tooltip = plc_revoked_privilege_will_destroy_io
	}
}
```