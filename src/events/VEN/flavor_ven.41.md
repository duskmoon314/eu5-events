## [flavor_ven.41] 维罗纳对威尼斯的效忠

### 时间范围
1337年1月1日 - 1836年1月1日，每月有 10% 概率触发。

### 触发条件
- 完全拥有省份定义 `verona_province`（即维罗纳省）。
- 正在对省份定义 `verona_province` 进行整合（`is_integrating`）。

### 关键效果
**选项：** `flavor_ven.41.a`
- 获得少量声望加成（`prestige_mild_bonus`）。
- 对于 `verona_province` 省份定义中所有由事件触发国（`root`）拥有的地块，其整合进度增加 50 点（`change_integration_progress = 50`）。

### 背景介绍
此事件模拟了历史上维罗纳地区对威尼斯共和国的归附与整合过程。在威尼斯共和国扩张其大陆领土（Terraferma）的背景下，维罗纳作为一个重要的内陆城市，其忠诚与整合对威尼斯巩固在意大利北部的统治具有战略意义。事件反映了威尼斯通过政治手段或地方精英的效忠，加速对已控制地区的行政与文化融合。

### 完整事件代码
```pdx
flavor_ven.41 = { #Devotion of Verona to Venice
	type = country_event
	title = flavor_ven.41.title
	desc = flavor_ven.41.desc
	fire_only_once = yes

	historical_info = flavor_ven.41.historical_info

	dynamic_historical_event = {
		tag = VEN
		from = 1337.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		own_entire_province = province_definition:verona_province
		is_integrating = province_definition:verona_province
	}

	option = {
		name = flavor_ven.41.a
		add_prestige = prestige_mild_bonus
		province_definition:verona_province = {
			every_location_in_province_definition = {
				limit = {
					owner = root
				}
				change_integration_progress = 50
			}
		}
	}
}
```