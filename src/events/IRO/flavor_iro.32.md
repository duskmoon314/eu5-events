## flavor_iro.32 摩拉维亚传教士的到来

**时间范围**：1700.1.1 - 1776.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有统治者。
- 名为 `shikellamy_overseer` 的人物存在。
- 国家拥有变量 `promoted_shikellamy`。
- 人物 `shikellamy_overseer` 存活且其所有者是当前国家。
- 至少有一个邻国拥有殖民特许状且其宗教属于基督教组。
- 宾夕法尼亚地区中，至少有一个地块的所有者是当前国家或其附庸，并且该地块至少有一个相邻地块已被当前国家发现，且该相邻地块的所有者拥有殖民特许状且其宗教属于基督教组。

**关键效果**：
- **选项 A：允许传教士留下（历史选项）**
  - 设置国家变量 `invited_moravian_missionaries`。
  - 在传教士到达的地块：
    - 增加 `prosperity_mild_bonus` 的繁荣度。
    - 该地块上所有属于当前国家的农民人口中，有 10% 的人口分裂出来并改信路德宗。

- **选项 B：禁止传教士留在村庄！**
  - 增加 `tribal_cohesion_mild_bonus` 的部落凝聚力。
  - 增加 `stability_mild_bonus` 的稳定度。

**背景介绍**：
该事件模拟了18世纪摩拉维亚传教士抵达易洛魁联盟的历史进程。随着欧洲殖民势力在北美东海岸的扩张，特别是拥有殖民特许状的基督教国家在宾夕法尼亚地区的渗透，传教活动成为文化接触与冲突的前沿。事件围绕一位关键人物Shikellamy展开，反映了易洛魁联盟在面对外来宗教和文化影响时可能采取的不同策略：接受传教士以获取可能的利益，或拒绝他们以维护传统社会结构和凝聚力。

**完整事件代码**：
```eu5
flavor_iro.32 = { # Arrival of the Moravian Missionaries
	type = country_event
	title = flavor_iro.32.title
	desc = flavor_iro.32.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = IRO
		from = 1700.1.1
		to = 1776.1.1
		monthly_chance = 10
	}

	trigger = {
		has_ruler = yes
		exists = character:shikellamy_overseer
		has_variable = promoted_shikellamy
		character:shikellamy_overseer ?= {
			is_alive = yes
			owner = ROOT
		}
		any_neighbor_country = {
			has_colonial_charters = yes
			religion.group = religion_group:christian	
		}	
		area:pennsylvania_area = {
			any_location_in_area = {
				OR = {
					owner ?= { is_subject_of = root }
					owner ?= root
				}
				any_neighbor_location = {
					is_discovered_by = root
					owner ?= {
						has_colonial_charters = yes
						religion.group = religion_group:christian
					}
				}				
			}
		}				
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= {
            save_scope_as = our_ruler
        }	
		character:shikellamy_overseer ?= {
			save_scope_as = target_character
		}
		area:pennsylvania_area = {
			random_location_in_area = {
				limit = {
					owner ?= root
					any_neighbor_location = {
						owner ?= {
							has_colonial_charters = yes
							religion.group = religion_group:christian
						}
					}
				}
				save_scope_as = missionaries_arrival_location_iro
			}
		}
		random_neighbor_country = {
			limit = {
				has_colonial_charters = yes
				religion.group = religion_group:christian
			}
			save_scope_as = colonial_nation_target
		}			
	}	
	
	illustration_tags = {
		10 = regular
		10 = interior
	}	

	option = { # Allow the missionaries to stay
		name = flavor_iro.32.a	
		historical_option = yes		
		set_variable = invited_moravian_missionaries	
		scope:missionaries_arrival_location_iro = {
			change_prosperity = prosperity_mild_bonus
			every_pop = {
				limit = {
					owner ?= root
					pop_type = pop_type:peasants
				}
				split_pop = { fraction = 0.10 religion = religion:lutheran }
			}	
		} 
	}
	option = { # Forbid the missionaries from staying in the village!
		name = flavor_iro.32.b		
		add_tribal_cohesion = tribal_cohesion_mild_bonus
		add_stability = stability_mild_bonus	
	}
}
```