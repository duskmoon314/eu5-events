## [flavor_hab.2400] 波西米亚联姻

### 时间范围
- **生效期**：1350.1.1 - 1450.1.1
- **触发概率**：每月 10% 概率

### 触发条件
事件仅对奥地利（HAB）触发，需满足以下所有条件：
- 国家波西米亚（c:BOH）存在
- 波西米亚不是奥地利的宿敌
- 波西米亚不是奥地利的交战国
- 奥地利拥有君主，且无摄政
- 奥地利未处于内战
- 奥地利政府类型为君主制
- 奥地利未与波西米亚处于共主邦联
- 奥地利未与波西米亚有王室联姻
- 奥地利君主为男性、未婚、成年、在世，且拥有王朝
- 波西米亚政府类型为君主制，且拥有君主
- 波西米亚君主至少有一名符合以下条件的女儿：女性、成年、年龄≤40岁、未婚、在世

### 关键效果
- **选项 A（历史选项）**：
  - 名称：`flavor_hab.2400.a`
  - 效果：波西米亚在7天后触发事件 `flavor_hab.2401`

- **选项 B**：
  - 名称：`flavor_hab.2400.b`
  - 效果：奥地利获得 `legitimacy_mild_penalty`（合法性轻度惩罚）

### 背景介绍
该事件模拟了14至15世纪间，奥地利哈布斯堡王朝与波西米亚王室通过联姻巩固政治关系的潜在历史进程。哈布斯堡家族长期通过战略婚姻扩大影响力，波西米亚作为神圣罗马帝国的重要选帝侯国，是其关键目标之一。此类联姻旨在加强王朝纽带，为未来领土继承或政治联盟奠定基础。

### 完整事件代码
```txt
flavor_hab.2400 = { #Bohemian Marriage
	hide_portraits = yes
	type = country_event
	title = flavor_hab.2400.title
	desc = flavor_hab.2400.desc

	historical_info = flavor_hab.2400.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1350.1.1
		to = 1450.1.1
		monthly_chance = 10
	}

	immediate = {
		character:boh_rudolf_habsburg ?= { save_scope_as = rudolf }
		ruler = {
			save_scope_as = austrian_ruler
		}
		c:BOH = {
			ruler = {
				save_scope_as = bohemian_ruler
				random_child = {
					limit = {
						is_female = yes
						is_adult = yes
						age_in_years <= 40
						is_married = no
						is_alive = yes
					}
					save_scope_as = target_princess
				}
			}
		}
	}

	trigger = {
		country_exists = c:BOH
		NOT = { c:BOH = { is_rival_of = root } }
		NOT = { c:BOH = { is_enemy_of = root } }
		has_ruler = yes
		has_regent = no
		in_civil_war = no
		government_type = government_type:monarchy
		NOT = { in_union_with = c:BOH }
		NOT = { has_royal_marriage_with = c:BOH }
		ruler = {
			is_female = no
			is_married = no
			is_adult = yes
			has_dynasty = yes
			is_alive = yes
		}
		c:BOH = {
			government_type = government_type:monarchy
			has_ruler = yes
			ruler = {
				any_child = {
					is_female = yes
					is_adult = yes
					age_in_years <= 40
					is_married = no
					is_alive = yes
				}
			}
		}
	}

	option = {
		name = flavor_hab.2400.a
		historical_option = yes
		c:BOH = {
			trigger_event_non_silently = { id = flavor_hab.2401 days = 7 }
		}
	}

	option = {
		name = flavor_hab.2400.b
		add_legitimacy = legitimacy_mild_penalty
	}
}
```