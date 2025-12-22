## [flavor_gen.11] 热那亚的安德烈亚·多里亚

### 时间范围
**1520.1.1 - 1699.1.1**，每月 **5%** 概率触发。

### 触发条件
- 国家政府类型为 **共和国**。
- 人物 **gen_andrea_doria** 存在。
- 人物 **gen_andrea_doria** 存活，且其拥有者为触发国。

### 关键效果
**选项一：`flavor_gen.11.b`**
- **历史选项**：是
- 获得 **巨额** 稳定度加成。
- 添加政府改革：**热那亚大议会与小议会**。
- 更改继承人选择方式为：**共和国两年任期制**。

**选项二：`flavor_gen.11.a`**
- 获得 **巨额** 政府权力惩罚。
- 将新统治者设置为 **安德烈亚·多里亚**。

### 背景介绍
此事件涉及16世纪热那亚共和国的重要人物安德烈亚·多里亚。作为杰出的海军将领和政治家，多里亚对热那亚的政治体制和国家命运产生了深远影响。事件反映了共和国在特定历史时期面临的政治抉择：是采纳多里亚推动的宪法改革，强化共和体制，还是直接赋予他最高权力，走向更个人化的统治。

### 完整事件代码
```txt
flavor_gen.11 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_gen.11.title
	desc = flavor_gen.11.desc
	
	dynamic_historical_event = {
		tag = GEN
		from = 1520.1.1
		to = 1699.1.1
		monthly_chance = 5
	}	
	trigger = {
		government_type = government_type:republic
		exists = character:gen_andrea_doria
		character:gen_andrea_doria = {
			is_alive = yes
			owner = root
		}
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:gen_andrea_doria = {
			save_scope_as = target_char
		}
		
	}
	option = {
		name = flavor_gen.11.b
		historical_option = yes
		add_stability = stability_extreme_bonus
		add_reform = government_reform:great_and_minor_councils_of_genoa
		change_heir_selection = heir_selection:republic_2_year_terms
	}
	option = {
		name = flavor_gen.11.a
		add_government_power = government_power_extreme_penalty
		set_new_ruler = scope:target_char
	}
}
```