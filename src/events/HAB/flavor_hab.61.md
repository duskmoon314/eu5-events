## flavor_hab.61 彼得·勃鲁盖尔登场

**时间范围**  
1560.1.1 - 1570.1.1（每月 1% 概率触发）

**触发条件**  
- 国家拥有统治者（`has_ruler = yes`）

**关键效果**  
- **选项 A（历史选项）**  
  - 花费 6 金币  
  - 获得少量威望  
  - 人物彼得·勃鲁盖尔加入我国  
  - 彼得·勃鲁盖尔获得“杰出人物”特质  

- **选项 B**  
  - 损失少量威望  
  - 彼得·勃鲁盖尔被秘密处决（无提示）

**背景介绍**  
彼得·勃鲁盖尔（约1525-1569）是文艺复兴时期尼德兰地区的重要画家，以描绘农民生活、风景和寓言场景闻名。他活跃于哈布斯堡王朝统治下的低地地区，其作品深刻反映了16世纪尼德兰的社会风貌与人文思想。本事件模拟了勃鲁盖尔在艺术生涯高峰期可能被宫廷赞助的历史情景。

**完整事件代码**  
```pdx
flavor_hab.61 = { #Pieter Bruegel
	type = country_event
	title = flavor_hab.61.title
	desc = flavor_hab.61.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1560.1.1
		to = 1570.1.1
		monthly_chance = 1
	}

	trigger = {
		has_ruler = yes
	}

	immediate = {
		create_character = {
			first_name = name_peter
			last_name = Bruegel
			birth_date = 1525.1.1
			birth_location = location:breda
			estate = estate_type:burghers_estate
			adm = { 20 70 }
			dip = { 20 70 }
			mil = { 20 70 }
			artist_skill = 0.90
			culture = culture:low_franconian
			artist = painter
			save_scope_as = target_character
			create_in_limbo = yes
		}
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_hab.61.a
		historical_option = yes

		change_gold_effect = { scale = -6 }
		add_prestige = prestige_mild_bonus
		scope:target_character = {
			move_country = root
		}
		scope:target_character = {
			add_trait = trait:prominent
		}
	}

	option = {
		name = flavor_hab.61.b
		add_prestige = prestige_mild_penalty
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```