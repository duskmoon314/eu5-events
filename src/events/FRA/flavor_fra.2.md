## flavor_fra.2 安茹对那不勒斯的宣称

**时间范围**：1400.1.1 - 1600.1.1（每月 10% 概率触发）

**触发条件**：
- 必须满足以下所有条件：
  - 玩家国家为 `FRA`（法国）。
  - 当前处于活跃的 `situation:italian_wars`（意大利战争）局势中。
  - 国家拥有统治者或摄政王。
  - 国家 `c:NAP`（那不勒斯）存在。
  - 那不勒斯满足以下条件：
    - 拥有统治者。
    - 其统治者满足以下任一条件：
      - 安茹王朝 (`dynasty:anjou_dynasty`) 不存在。
      - 其王朝不是安茹王朝。
      - 其王朝与法国当前统治者或摄政王的王朝不同。
    - 是以下任一国际组织的成员，且该组织不包含法国：
      - `international_organization:foreign_league_france`
      - `international_organization:foreign_league_hre`
      - `international_organization:foreign_league_iberia`
      - `international_organization:italian_league_3`
      - `international_organization:italian_league_2`
      - `international_organization:italian_league_1`
  - 法国未与那不勒斯处于联合统治状态。

**关键效果**：
- **选项 A (flavor_fra.2.a) - 历史选项**：
  - 对那不勒斯 (`c:NAP`) 添加一个由法国统治者 (`scope:ruler_fra`) 发起的 `casus_belli:cb_claim_throne`（宣称王位）的宣战理由。
  - 所有已知的、在以下任一地区拥有省份的国家，将对法国添加 `fra_claimed_naples` 意见修正：
    - `area:sicily_area`（西西里地区）
    - `area:campania_area`（坎帕尼亚地区）
    - `area:apulia_area`（阿普利亚地区）
- **选项 B (flavor_fra.2.b)**：
  - 所有已知的、信仰基督教且在以下任一地区拥有省份的国家，将对法国添加 `fra_did_not_claim_naples` 意见修正：
    - `area:sicily_area`（西西里地区）
    - `area:campania_area`（坎帕尼亚地区）
    - `area:apulia_area`（阿普利亚地区）

**背景介绍**：
此事件反映了法国王室（瓦卢瓦家族）对那不勒斯王国的历史宣称。这一宣称源于中世纪安茹王朝对南意大利的统治。随着意大利战争的爆发，法国国王查理八世及其继任者路易十二试图利用这一宣称，以继承安茹家族遗产的名义，介入意大利半岛事务并争夺那不勒斯王位，从而与西班牙哈布斯堡王朝和意大利本土势力发生冲突。

**完整事件代码**：
```txt
flavor_fra.2 = { # The Anjou Claim to Naples
	type = country_event
	title = flavor_fra.2.title
	desc = flavor_fra.2.desc
	historical_info = flavor_fra.2.historical_info


	fire_only_once = yes
	dynamic_historical_event = {
		tag = FRA
		from = 1400.1.1
		to = 1600.1.1
		monthly_chance = 10
	}

	trigger = {
		is_situation_active = situation:italian_wars
		OR = {
			has_ruler = yes
			has_regent = yes
		}
		country_exists = c:NAP
		c:NAP = {
			has_ruler = yes
			ruler ?= {
				OR = {
					NOT = {
						dynasty_exists = anjou_dynasty
					}
					dynasty != dynasty:anjou_dynasty
				}
				dynasty != root.ruler_or_heir_if_regent.dynasty
			}
			any_international_organizations_member_of = {
				OR = {
					this = international_organization:foreign_league_france
					this = international_organization:foreign_league_hre
					this = international_organization:foreign_league_iberia
					this = international_organization:italian_league_3
					this = international_organization:italian_league_2
					this = international_organization:italian_league_1
				}
				NOT = { has_member = root }
			}
		}
		NOT = { in_union_with = c:NAP }
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_variable = { name = nap_fra_event_fired value = 1 } # Prevents 'repeat' with flavor_fra.2102
        ruler_or_regent ?= {
            save_scope_as = ruler_fra
        }
        c:NAP = {
            ruler ?= {
                save_scope_as = ruler_nap
            }
        }
	}

	option = {
		name = flavor_fra.2.a
		historical_option = yes
		add_casus_belli = {
			target = c:NAP
			type = casus_belli:cb_claim_throne
			character = scope:ruler_fra
		}
		every_known_country = {
			limit = {
				any_owned_location = {
					OR = {
						area = area:sicily_area
						area = area:campania_area
						area = area:apulia_area
					}
				}
			}
			add_opinion = { target = root modifier = fra_claimed_naples }
		}
	}
	option = {
		name = flavor_fra.2.b
		every_known_country = {
			limit = {
				religion.group = religion_group:christian
				any_owned_location = {
					OR = {
						area = area:sicily_area
						area = area:campania_area
						area = area:apulia_area
					}
				}
			}
			add_opinion = { target = root modifier = fra_did_not_claim_naples }
		}
	}
}
```