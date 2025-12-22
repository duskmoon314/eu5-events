## flavor_ven.30 地中海海军霸权

**时间范围**：1437.1.1 - 1836.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有统治者。
- 在以下所有地理区域内，没有其他国家的海军规模大于威尼斯：
  - 巴尔干地区
  - 意大利地区
  - 埃及地区
  - 马格里布地区
  - 加泰罗尼亚地区

**关键效果**：
- **选项**：`flavor_ven.30.a`
  - 获得海军传统极端增益。
  - 获得国家修正 `ven_mare_nostrum`，持续25年（模式为叠加并延长）。
  - 触发事件时的统治者获得行政、外交、军事能力各10-20点。

**背景介绍**：
在15至19世纪，威尼斯共和国凭借其强大的海军力量、遍布地中海的要塞网络和繁荣的海上贸易，一度成为地中海的支配性海上强国。该事件模拟了威尼斯在特定历史时期内，当其海军力量在环地中海关键区域（包括巴尔干、意大利、埃及、马格里布和加泰罗尼亚）均无其他国家能及时所获得的声望与统治者的能力提升，象征着其“我们的海”的霸权地位。

**完整事件代码**：
```pdx
flavor_ven.30 = { #Mediterranean Naval Superpower
	hide_portraits = yes
	type = country_event
	title = flavor_ven.30.title
	desc = flavor_ven.30.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = VEN
		from = 1437.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	image = "gfx/interface/illustrations/units/navy_heavy_ship_3.dds"

	trigger = {
		has_ruler = yes
		region:balkan_region = {
			NOT = {
				any_present_country = {
					navy_size > root.navy_size
				}
			}
		}
		region:italy_region = {
			NOT = {
				any_country_with_capital_in_geography = {
					navy_size > root.navy_size
				}
			}
		}
		region:egypt_region = {
			NOT = {
				any_country_with_capital_in_geography = {
					navy_size > root.navy_size
				}
			}
		}
		region:maghreb_region = {
			NOT = {
				any_country_with_capital_in_geography = {
					navy_size > root.navy_size
				}
			}
		}
		area:catalonia_area = {
			NOT = {
				any_country_with_capital_in_geography = {
					navy_size > root.navy_size
				}
			}
		}
	}

	immediate = {
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_ven.30.a
		add_navy_tradition = navy_tradition_extreme_bonus
		add_country_modifier = {
			modifier = ven_mare_nostrum
			years = 25
			mode = add_and_extend
		}

		scope:target_ruler = {
			add_adm = { 10 20 }
			add_dip = { 10 20 }
			add_mil = { 10 20 }
		}
	}
}
```