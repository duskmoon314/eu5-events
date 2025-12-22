## flavor_hun.250 奥斯曼边境的基督徒难民

**时间范围**：1300.1.1 - 1600.1.1，每月 10% 概率

**触发条件**：
- 事件仅对匈牙利（HUN）触发。
- 匈牙利与奥斯曼（TUR）接壤。
- 奥斯曼国家存在。
- 匈牙利不是奥斯曼的附庸国。
- 匈牙利的非农村省份数量少于奥斯曼。
- 匈牙利未与奥斯曼结盟。
- 奥斯曼完全控制瓦拉几亚地区（area:wallachia_area）或摩尔达维亚地区（area:moldavia_area）。

**关键效果**：
- **选项 A (flavor_hun.250.a)**：
  - 从奥斯曼控制下的一个特定省份（该省份位于瓦拉几亚或摩尔达维亚地区，且主流宗教为基督教）向匈牙利首都省份发起移民。
  - 移民宗教与来源省份的主流宗教相同。
  - 移民规模为 0.100，持续 360 个月。

- **选项 B (flavor_hun.250.b)**：
  - 为匈牙利增加少量稳定度（stability_mild_bonus）。

**背景介绍**：
在14至16世纪，随着奥斯曼帝国向巴尔干和东欧扩张，特别是完全控制了瓦拉几亚和摩尔达维亚等公国后，大量当地基督徒面临着政治压迫、宗教差异或寻求更好生活的压力。与奥斯曼接壤且国力相对较弱的匈牙利王国，成为了这些难民一个潜在的避难所。此事件模拟了来自奥斯曼边境地区的基督教人口向匈牙利迁移的历史现象，匈牙利统治者需要决定是接纳这些移民以增加人口和特定信仰群体，还是专注于维护国内稳定。

**完整事件代码**：
```pdx
flavor_hun.250 = {
	type = country_event
	fire_only_once = yes
	title = flavor_hun.250.title
	desc = flavor_hun.250.desc

	dynamic_historical_event = {
		tag = HUN
		from = 1300.1.1
		to = 1600.1.1
		monthly_chance = 10
	}

	trigger = {
		is_neighbor_of = c:TUR
		country_exists = c:TUR
		NOT = {	is_subject_of = c:TUR }
		num_of_non_rural < c:TUR.num_of_non_rural
		NOT = {	is_allied_with = { target = c:TUR } }
		c:TUR = {
			OR = {
				own_entire_area = area:wallachia_area
				own_entire_area = area:moldavia_area
			}
		}

	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		c:TUR = {
			ordered_owned_location = {
				limit = {
					dominant_religion.group = religion_group:christian
					OR = {
						area = area:wallachia_area
						area = area:moldavia_area
					}
				}
				order_by = population

				max = 1
				province_definition = {
					save_scope_as = origin_province
				}
				dominant_religion = {
					save_scope_as = origin_religion
				}
			}
		}
	}

	option = {
		name = flavor_hun.250.a
		add_migration = {
			owner = root
			from = scope:origin_province
			to = capital.province_definition
			religion = scope:origin_religion
			amount = 0.100
			months = 360
		}
	}
	option = {
		name = flavor_hun.250.b
		add_stability = stability_mild_bonus
	}
}
```