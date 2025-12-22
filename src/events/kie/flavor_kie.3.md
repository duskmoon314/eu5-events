## flavor_kie.3 基辅神职人员的到来

**时间范围**：1680.1.1 - 1730.1.1（每月 3% 概率）
**触发条件**：
- 拥有基辅（kyiv）地区。
- 国家宗教为东正教（orthodox）。
- 国家等级（country_rank_level）至少为 3。

**关键效果**：
- **选项 A (flavor_kie.3.a)**：
  - 花费一定金钱（`change_gold_effect = { scale = -1 }`）。
  - 将创建的人物（吉迪恩·切特维尔廷斯基）引入本国。
- **选项 B (flavor_kie.3.b)**：
  - 秘密处决创建的人物（吉迪恩·切特维尔廷斯基）。
  - 国家威望轻微下降（`add_prestige = prestige_mild_penalty`）。
- **选项 C (flavor_kie.3.c)**：
  - **触发条件**：仅当国家为 `ZAZ` 时可用。
  - 将创建的人物（吉迪恩·切特维尔廷斯基）引入本国。
  - 获得轻微的外交官数量加成（`add_diplomats = diplomats_mild_bonus`）。
  - 基辅地区获得轻微的：
    - 发展度加成（`change_development = development_mild_bonus`）。
    - 繁荣度加成（`change_prosperity = prosperity_mild_bonus`）。
    - 控制度加成（`change_control = control_mild_bonus`）。
- **选项 D (flavor_kie.3.d)**：
  - **触发条件**：国家为 `RUS` 且主流文化**不是**鲁塞尼亚（ruthenian）文化。
  - 将创建的人物（吉迪恩·切特维尔廷斯基）引入本国。
  - 对鲁塞尼亚（ruthenian）文化造成轻微的：
    - 文化影响力惩罚（`add_cultural_influence = cultural_influence_mild_penalty`）。
    - 文化传统惩罚（`add_cultural_tradition = cultural_tradition_mild_penalty`）。
  - 对本国主流文化带来轻微的：
    - 文化影响力加成（`add_cultural_influence = cultural_influence_mild_bonus`）。
    - 文化传统加成（`add_cultural_tradition = cultural_tradition_mild_bonus`）。
  - 获得轻微的宗教影响力加成（`add_religious_influence = religious_influence_mild_bonus`）。

**背景介绍**：
在17世纪末至18世纪初，东正教在基辅地区的影响力依然深远。一位名为吉迪恩·切特维尔廷斯基的鲁塞尼亚东正教神职人员（出生于1648年5月3日，基辅）因其出色的行政与外交才能（行政75，外交80）而闻名。此时，任何控制着基辅、信奉东正教并达到一定地位的国家，都可能面临是否接纳、利用或排斥这位有影响力人物的抉择。不同国家的选择将带来截然不同的政治、文化与宗教后果。

**完整事件代码**：
```pdx
flavor_kie.3 = {
	type = country_event
	title = flavor_kie.3.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					tag = RUS
				}
				desc = flavor_kie.3.desc_RUS
			}
			triggered_desc = {
				trigger = {
					tag = ZAZ
				}
				desc = flavor_kie.3.desc_ZAZ
			}
			triggered_desc = {
				trigger = { always = yes }
				desc = flavor_kie.3.desc
			}
		}
	}

	dynamic_historical_event = {
		tag = KIE
		tag = UKR
		tag = RUS
		tag = ZAZ
		from = 1680.1.1
		to = 1730.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		owns = location:kyiv
		religion = religion:orthodox
		country_rank_level >= 3
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			estate = estate_type:clergy_estate
			first_name = name_gideon
			last_name = chetvertinsky
			birth_date = 1648.5.3
			adm = 75
			dip = 80
			mil = 30
			culture = culture:ruthenian
			religion = religion:orthodox
			birth_location = location:kyiv
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}

		location:kyiv ?= {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_kie.3.a

		change_gold_effect = { scale = -1 }

		scope:target_character = {
			move_country = ROOT
		}
	}

	option = {
		name = flavor_kie.3.b

		kill_character_silently = {
			target = scope:target_character
		}

		add_prestige = prestige_mild_penalty
	}

	option = {
		name = flavor_kie.3.c

		trigger = {
			tag = ZAZ
		}

		scope:target_character = {
			move_country = ROOT
		}

		add_diplomats = diplomats_mild_bonus
		scope:target_location ?= {
			change_development = development_mild_bonus
			change_prosperity = prosperity_mild_bonus
			change_control = control_mild_bonus
		}
	}

	option = {
		name = flavor_kie.3.d

		trigger = {
			tag = RUS
			NOT = {
				culture = culture:ruthenian
			}
		}

		scope:target_character = {
			move_country = ROOT
		}

		culture:ruthenian = {
			add_cultural_influence = cultural_influence_mild_penalty
			add_cultural_tradition = cultural_tradition_mild_penalty
		}

		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
			add_cultural_tradition = cultural_tradition_mild_bonus
		}

		add_religious_influence = religious_influence_mild_bonus
	}
}
```