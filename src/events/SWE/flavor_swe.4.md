## flavor_swe.4 瑞典宗教改革

**时间范围**：1450.1.1 - 1600.1.1（每月 5% 概率）

**触发条件**：
- 国家不是附庸国。
- 国家未处于战争状态。
- 国家内路德宗信仰的人口比例大于0。

**关键效果**：
- **选项 A (flavor_swe.4.a) [历史选项]**：
  - 如果国家国教不是路德宗：
    - 将国家国教改为路德宗。
    - 将统治者及其家族的信仰改为路德宗。
    - 在所有拥有的地区，将20%的天主教人口转换为路德宗人口。
  - 获得一笔金钱（数额为2倍规模）。
- **选项 B (flavor_swe.4.b)**：
  - **触发前提**：国家国教不是路德宗。
  - 获得少量威望加成。

**背景介绍**：
该事件模拟了16世纪瑞典宗教改革的历史进程。在古斯塔夫·瓦萨国王的推动下，瑞典逐渐脱离罗马天主教会，接受马丁·路德的教义，确立了路德宗为国教。这一转变不仅改变了国家的宗教信仰结构，也深刻影响了政治权力和社会组织，巩固了王权并削弱了教会势力。

**完整事件代码**：
```plaintext
flavor_swe.4 = {
	type = country_event
	fire_only_once = yes
	title = flavor_swe.4.title
	desc = flavor_swe.4.desc
	historical_info = flavor_swe.4.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1450.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	trigger = {
		is_subject = no
		at_war = no
		"religion_percentage_in_country(religion:lutheran)" > 0
	}

	option = {
		name = flavor_swe.4.a
		historical_option = yes

		if = {
			limit = {
				religion != religion:lutheran
			}
			change_religion = religion:lutheran
			change_religion_for_ruler_and_family = { country = ROOT religion = religion:lutheran }
			
			custom_tooltip = {
				text = flavor_swe.4.a.custom
				every_owned_location = {
					every_pop = {
						limit = { religion = religion:catholic }
						split_pop = {
							fraction = 0.20
							religion = religion:lutheran
						}
					}
				}

			}
		}
		change_gold_effect = { scale = 2 }
	}
	option = {
		name = flavor_swe.4.b
		trigger = {
			religion != religion:lutheran
		}
		add_prestige = prestige_mild_bonus
	}
}
```