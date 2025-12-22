## flavor_hun.220 匈牙利境内的塞尔维亚移民

**时间范围**：1337.1.1 - 1600.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教属于基督教组。
- 拥有贝尔格莱德地区。
- 塞尔维亚国家不存在。
- 未与奥斯曼帝国结盟。
- 贝尔格莱德地区的主流文化是塞尔维亚文化。
- 奥斯曼帝国拥有至少一个主流文化为塞尔维亚文化的地区。

**关键效果**：
- **选项**：`flavor_hun.220.a`
  - 效果：从奥斯曼帝国的一个塞尔维亚文化省份向匈牙利的贝尔格莱德省份发起移民。
  - 具体修正：在240个月内，迁移相当于原省份20%人口的塞尔维亚文化人口至贝尔格莱德。

**背景介绍**：
在14至16世纪，随着奥斯曼帝国在巴尔干地区的扩张，许多塞尔维亚人被迫或主动迁离故土。匈牙利王国，特别是其控制的贝尔格莱德地区，成为了部分塞尔维亚移民的潜在目的地。此事件模拟了在特定历史条件下，塞尔维亚人口从奥斯曼帝国向匈牙利统治下的贝尔格莱德迁移的过程，反映了这一时期巴尔干地区复杂的人口流动与民族分布变化。

**完整事件代码**：
```pdx
flavor_hun.220 = {
	type = country_event
	title = flavor_hun.220.title
	desc = flavor_hun.220.desc
	fire_only_once = yes

	dynamic_historical_event = {
		tag = HUN
		from = 1337.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {
		religion.group = religion_group:christian
		owns = location:belgrad
		NOT = {	country_exists = c:SER }
		NOT = {	is_allied_with = { target = c:TUR } }
		location:belgrad = {
			dominant_culture = culture:serbian
		}
		c:TUR = {
			any_owned_location = {
				dominant_culture = culture:serbian
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		location:belgrad = {
			save_scope_as = belgrade_localized
		}
		c:TUR = {
			ordered_owned_location = {
				limit = {
					dominant_culture = culture:serbian
				}
				order_by = population

				max = 1
				province_definition = {
					save_scope_as = origin_province
				}
			}
		}
	}

	option = {
		name = flavor_hun.220.a
		add_migration = {
			owner = root
			from = scope:origin_province
			to = location:belgrad.province_definition
			culture = culture:serbian
			amount = 0.200
			months = 240
		}
	}
}
```