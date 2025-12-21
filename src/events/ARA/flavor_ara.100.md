## flavor_ara.100 Tirant lo Blanch

**时间范围**：1465.1.1 - 1515.1.1 （每月 5% 概率）

**触发条件**：
- 国家拥有瓦伦西亚（Valencia）地区。
- 加泰罗尼亚（Catalan）文化满足以下条件：
  - 文化影响力（cultural_influence）大于 20。
  - 文化传统（cultural_tradition）大于 20。

**关键效果**：
- **选项 A（历史选项）**：
  - 为加泰罗尼亚文化增加中等幅度的文化影响力（cultural_influence_mild_bonus）。
  - 增加少量威望（prestige_weak_bonus）。
  - 在瓦伦西亚地区创建一件艺术品：
    - 类型：小说（novel）
    - 关键标识：tirant_blanch
    - 质量：85
    - 艺术家：若事件在1485年之前触发，则创建并指定一位名为“Joanot Martorell”的加泰罗尼亚贵族作家（艺术家技能 0.85）作为创作者。

**背景介绍**：
该事件模拟了加泰罗尼亚骑士小说《白骑士蒂朗》（Tirant lo Blanch）的创作与影响。这部由瓦伦西亚贵族作家琼诺特·马托雷尔（Joanot Martorell）创作的小说，是文艺复兴时期重要的文学作品，对伊比利亚半岛乃至欧洲的骑士文学和加泰罗尼亚文化产生了深远影响。事件反映了在特定文化繁荣条件下，文学杰作的诞生如何提升国家文化声望。

**完整事件代码**：
```pdx
flavor_ara.100 = { #Tirant lo Blanch
	type = country_event
	title = flavor_ara.100.title
	desc = flavor_ara.100.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = ARA
		from = 1465.1.1
		to = 1515.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:valencia
		culture:catalan = {
			cultural_influence > 20
			cultural_tradition > 20
		}
	}
	
	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		if = {
			limit = {
				NOT = { current_year >= 1485 }
			}
			create_character = {
				first_name = name_john #Joanot
				last_name = Martorell
				birth_date = 1410.1.1
				adm = 60
				dip = 55
				mil = 70
				birth_location = location:valencia
				artist = writer
				artist_skill = 0.85
				culture = culture:catalan
				estate = estate_type:nobles_estate
				save_scope_as = target_artist
			}
		}
	}

	option = {
		name = flavor_ara.100.a

		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}
		add_prestige = prestige_weak_bonus
		location:valencia = {
			create_art = {
				artist = scope:target_artist
				quality = 85
				type = work_of_art_type:novel
				key = tirant_blanch
			}
		}
	}
}
```