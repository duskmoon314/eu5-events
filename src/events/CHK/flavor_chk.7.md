## flavor_chk.7 卡霍基亚粮食状况恶化

**时间范围**：1337.1.1 - 1437.1.1，每月 8% 概率触发

**触发条件**：
- 国家拥有统治者 (`has_ruler = yes`)。
- 国家控制卡霍基亚地区 (`owns = location:cahokia`)。

**关键效果**：
- **选项 A：派遣战团去获取水果**
  - **历史选项**：是
  - 为国家添加修正 `chk_warbands_for_food_aggression`，持续 20 年。
  - 在首都地区施加 `antagonism_chk_raiding_neighbors_for_food` 敌对关系修正，效果值为 -5。
  - 首都市场添加临时需求 `demand:chk_stealing_of_foods`，持续 240 个月。

- **选项 B：这会过去的。**
  - 国家稳定度受到轻微惩罚 (`add_stability = stability_mild_penalty`)。
  - 卡霍基亚地区添加修正 `chk_food_conditions_horrific`，持续 15 年。

**背景介绍**：
在14至15世纪，北美密西西比文化的重要中心卡霍基亚面临着日益严峻的粮食危机。人口压力、气候变化或资源管理问题可能导致食物短缺，迫使社会领导者做出艰难抉择：是采取更具侵略性的策略向外获取资源，还是承受内部动荡并寄希望于情况自行好转。这一事件反映了前哥伦布时期大型定居点在环境与社会压力下的脆弱性。

**完整事件代码**：
```eu5
flavor_chk.7 = { # Worsening Food Conditions of Cahokia
	type = country_event
	title = flavor_chk.7.title
	desc = flavor_chk.7.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHK
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 8
	}

	trigger = {
		has_ruler = yes
        owns = location:cahokia	
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		ruler ?= {
            save_scope_as = our_ruler
        }	
	}	
	
	illustration_tags = {
		10 = angry
		10 = exterior
	}	

	option = { # Dispatch Warbands to retrieve fruits
		name = flavor_chk.7.a	
		historical_option = yes	
		add_country_modifier = { modifier = chk_warbands_for_food_aggression years = 20 mode = add }
		drop_antagonism_bomb = {
			target = capital
			modifier = antagonism_chk_raiding_neighbors_for_food
			value = -5
		}	
		capital.market = {
			add_temporary_demand = { 
				type = demand:chk_stealing_of_foods
				months = 240
			}
		}					
	}
	
	option = { # This will blow over.
		name = flavor_chk.7.b	
		add_stability = stability_mild_penalty
		location:cahokia = {
			add_location_modifier = {
				modifier = chk_food_conditions_horrific
				years = 15
				mode = add
			}
		}				
	}
}
```