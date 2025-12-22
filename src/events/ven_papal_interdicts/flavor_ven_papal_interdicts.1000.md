## [flavor_ven_papal_interdicts.1000] 威尼斯与教皇禁令

**时间范围**：1475.1.1 - 1530.1.1（每月 10% 概率）

**触发条件**：
- 教皇国（PAP）存在。
- 本国已采用“威尼斯优先”政策。
- 本国拥有至少一个位于以下任一地区的省份：
  - 托斯卡纳地区
  - 艾米利亚地区
  - 马尔凯地区

**关键效果**：
- **选项 A**（历史选项）：
  - 国家威望遭受极端惩罚。
  - 教皇国（PAP）将静默触发事件 `flavor_ven_papal_interdicts.1001`。
- **选项 B**：
  - 国家采用“基督教优先”政策。

**背景介绍**：
在15世纪末至16世纪初，威尼斯共和国因其在意大利半岛的领土扩张与教皇国产生了严重冲突。教皇多次对威尼斯发布禁令，试图限制其政治与宗教影响力。本事件模拟了威尼斯在控制部分意大利中部地区后，面临教皇施压并需做出回应的历史情境。

**完整事件代码**：
```txt
flavor_ven_papal_interdicts.1000 = {
	type = country_event
	title = flavor_ven_papal_interdicts.1000.title
	desc = flavor_ven_papal_interdicts.1000.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1475.1.1
		to = 1530.1.1
		monthly_chance = 10
	}

	trigger = {
		country_exists = c:PAP
		has_policy = venetian_first
		
		any_owned_location = {
			OR = {
				area = area:tuscany_area
				area = area:emilia_area
				area = area:marche_area
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = { 
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		save_scope_as = target_sinner_country 
	}

	option = {
		name = flavor_ven_papal_interdicts.1000.a
		historical_option = yes
		add_prestige = prestige_extreme_penalty
		c:PAP = {
			trigger_event_silently = { id = flavor_ven_papal_interdicts.1001 }
		}
	}
	option = {
		name = flavor_ven_papal_interdicts.1000.b
		add_policy = policy:christian_first
	}
}
```