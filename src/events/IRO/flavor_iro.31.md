## [flavor_iro.31] 希克勒米与步行购买

### 时间范围
**1700.1.1 - 1776.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家拥有统治者。
- 名为 `shikellamy_overseer` 的人物存在。
- 国家拥有变量 `promoted_shikellamy`。
- 人物 `shikellamy_overseer` 存活且效忠于触发国。
- **宾夕法尼亚地区**内，至少有一个地点满足以下条件：
  - 该地点的所有者是触发国或其附属国。
  - 并且该地点至少有一个相邻地点满足：
    - 该相邻地点已被触发国发现。
    - 该相邻地点的所有者拥有殖民特许状，且其宗教属于基督教组。
- **特拉华省份**内，没有任何一个地点的所有者是触发国。

### 关键效果
**选项 A：同意与 `<殖民国家名>` 进行购买**
- **历史选项**：是。
- 与目标殖民国家互相添加 `iro_walking_sale` 观点修正。
- 获得金钱，数额为目标殖民国家月贸易与税收收入的 **4倍**。
- 将 **特拉华省份** 内所有不属于该殖民国家的地点，添加为该殖民国家的核心。

**选项 B：我们无法同意这个提议！**
- 获得少量威望惩罚。
- 获得少量稳定度加成。
- 与目标殖民国家互相添加 `refused_iro_walking_sale` 观点修正。

### 背景介绍
该事件模拟了历史上著名的“步行购买”事件。在18世纪，宾夕法尼亚的殖民者与易洛魁联盟（特别是通过名为希克勒米的监督者）进行谈判，试图通过一次“步行”测量的方式，获取特拉华河谷的大片土地。该协议因对“步行”距离的解释存在巨大争议而闻名，殖民者通过快速行走者极大地扩大了声称的土地范围，导致与原住民关系的长期紧张和冲突。

### 完整事件代码
```txt
flavor_iro.31 = { # Shikellamy and the Walking Purchase
	type = country_event
	title = flavor_iro.31.title
	desc = flavor_iro.31.desc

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
		NOT = {
			province_definition:delaware_province = {
				any_location_in_province_definition = {
					owner ?= ROOT
				}
			}		
		}	
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
            save_scope_as = our_ruler
        }	
		character:shikellamy_overseer ?= {
			save_scope_as = target_character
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

	option = { # Agree to the Purchase with <colonial_name>
		name = flavor_iro.31.a	
		historical_option = yes	
		add_opinion = { target = scope:colonial_nation_target modifier = iro_walking_sale }
		reverse_add_opinion = { target = scope:colonial_nation_target modifier = iro_walking_sale }	
		add_gold = {
			value = scope:colonial_nation_target.monthly_income_trade_and_tax
			multiply = 4
		}	
		province_definition:delaware_province = {
			every_location_in_province_definition = {
				limit = {
					NOT = { owner ?= scope:colonial_nation_target }
				}
				add_core = scope:colonial_nation_target
			}
		}			
	}
	
	option = { # We cannot agree to this proposal!
		name = flavor_iro.31.b	
		add_prestige = prestige_mild_penalty
		add_stability = stability_mild_bonus
		add_opinion = { target = scope:colonial_nation_target modifier = refused_iro_walking_sale }	
		reverse_add_opinion = { target = scope:colonial_nation_target modifier = refused_iro_walking_sale }			
	}
}
```