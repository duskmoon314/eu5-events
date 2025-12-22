## flavor_kni_pap.4 圣约翰骑士团获得安纳托利亚领地

**时间范围**：无具体起止日期（`from`/`to`未定义），事件在满足触发条件后持续有效。

**触发条件**：
- 当前国家**未**拥有变量 `flavor_kni_pap_4_lock`。
- 国家标签为 **KNI**（圣约翰骑士团）的国家拥有变量 `participated_in_smyrniote_crusade`（意为“参与了士麦那十字军”）。

**关键效果**：
- **选项 A (flavor_kni_pap.4.a) - 历史选项**
  - 为国家添加一个名为 `kni_cession_of_anatolia_to_holy_order` 的国家修正，持续 **40年**。
  - 将 **西安纳托利亚地区 (area:west_anatolia_area)** 的所有省份所有权转移给 **KNI**（圣约翰骑士团）。
  - 触发 **KNI** 的后续事件 `flavor_kni_pap.5`。

- **选项 B (flavor_kni_pap.4.b)**
  - 为国家增加 **少量威望 (prestige_mild_bonus)**。

**背景介绍**：
此事件模拟了14世纪后期，圣约翰骑士团（医院骑士团）在参与针对奥斯曼帝国的“士麦那十字军”军事行动后，可能从教廷或其他基督教势力获得安纳托利亚西部领土作为奖励或封地的历史可能性。选项A代表了骑士团接受并整合这片新领地，从而在地中海东岸获得更稳固的立足点，并开启后续的统治与发展进程。

**完整事件代码**：
```pdx
flavor_kni_pap.4 = { 
	hide_portraits = yes
	type = country_event
	title = flavor_kni_pap.4.title
	desc = flavor_kni_pap.4.desc

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		set_variable = flavor_kni_pap_4_lock
		c:KNI = {
			save_scope_as = target_country
		}
		save_scope_as = the_from
	}

	trigger = {
		NOT = { has_variable = flavor_kni_pap_4_lock }
		c:KNI = {
			has_variable = participated_in_smyrniote_crusade
		}
	}

	option = {
		name = flavor_kni_pap.4.a
		
		historical_option = yes

		add_country_modifier = {
			modifier = kni_cession_of_anatolia_to_holy_order
			years = 40
		}
		show_as_tooltip = {
			every_province = {
				limit = {
					area = area:west_anatolia_area
				}
				change_province_owner = scope:target_country
			}
		}
		scope:target_country = {
			trigger_event_non_silently = flavor_kni_pap.5
		}
	}

	option = {
		name = flavor_kni_pap.4.b
		
		add_prestige = prestige_mild_bonus
	}
	after = {
		remove_variable = flavor_kni_pap_4_lock
	}
}
```