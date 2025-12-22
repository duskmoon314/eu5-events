## [flavor_nap.403] 那不勒斯共和国的建立

**时间范围**  
无指定 `from` 和 `to` 日期，事件为条件触发，无 `monthly_chance` 概率。

**触发条件**  
代码中未定义 `trigger` 字段，事件可能由其他游戏机制或前置事件触发。

**关键效果**  
- **选项 A** (`flavor_nap.403.a`)  
  启用 `nap_republic_of_napoli_buffs` 效果，并为国家添加持续 **40 年** 的修正项 `nap_favor_monarchy`。

- **选项 B** (`flavor_nap.403.b`)  
  启用 `nap_republic_of_napoli_buffs` 效果，并为国家添加持续 **40 年** 的修正项 `nap_favor_republic`。

**背景介绍**  
该事件模拟了那不勒斯共和国建立的历史时刻。在18世纪末至19世纪初的意大利，那不勒斯地区经历了多次政治动荡，包括法国大革命影响下的共和运动与波旁王朝复辟的反复斗争。此事件反映了当地在君主制与共和制之间的政治抉择，以及不同政治倾向对地区发展的长期影响。

**完整事件代码**
```txt
flavor_nap.403 = { #Establishment of the Republic of Naples - as the nation
	type = country_event

	title = flavor_nap.403.title
	desc = flavor_nap.403.desc

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_nap.403.a

		nap_republic_of_napoli_buffs = yes

		add_country_modifier = {
			modifier = nap_favor_monarchy
			years = 40
		}
	}
	option = {
		name = flavor_nap.403.b

		nap_republic_of_napoli_buffs = yes

		add_country_modifier = {
			modifier = nap_favor_republic
			years = 40
		}
	}
}
```