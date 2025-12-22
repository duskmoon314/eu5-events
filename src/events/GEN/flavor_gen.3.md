## [flavor_gen.3] 君士坦丁堡陷落后的热那亚商人

### 时间范围
1300.1.1 - 1550.1.1，每月 5% 概率触发

### 触发条件
- 国家政体为 `government_reform:merchant_republic`（商人共和国）。
- 国家 `c:TUR`（奥斯曼土耳其）存在。
- 地区 `location:constantinople`（君士坦丁堡）的所有者为 `c:TUR`（奥斯曼土耳其）。
- 在任何位于 `area:crimea_area`（克里米亚地区）的市场中拥有商人。
- 首都所在地区 **不** 是 `area:crimea_area`（克里米亚地区）。

### 关键效果
**选项 A：`flavor_gen.3.a`（历史选项）**
- 为 `c:TUR`（奥斯曼土耳其）静默触发事件 `flavor_gen.4`，延迟 23 天。

**选项 B：`flavor_gen.3.b`**
- 为国家添加 `prestige_extreme_penalty`（声望极端惩罚）。

### 背景介绍
1453年，奥斯曼帝国攻陷君士坦丁堡，标志着拜占庭帝国的终结。这一重大历史事件深刻影响了地中海东部的贸易格局。作为当时重要的海上商业共和国，热那亚在克里米亚等地拥有广泛的贸易网络和殖民地。君士坦丁堡的陷落迫使热那亚商人必须重新评估他们在黑海及东地中海的商业利益与政治立场，以适应新的地缘政治现实。

### 完整事件代码
```plaintext
flavor_gen.3 = {
	type = country_event
	title = flavor_gen.3.title
	desc = flavor_gen.3.desc
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = GEN
		from = 1300.1.1
		to = 1550.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = exterior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		set_variable = {
			name = gen_had_fall_of_constantinople
			value = 1
		}
	}
	
	
	trigger = {
		has_reform = government_reform:merchant_republic
		country_exists = c:TUR
		location:constantinople = {
			owner = c:TUR
		}
		
		any_market_with_merchants = {
			location.area = area:crimea_area
		}
		
		NOT = {
			capital.area = area:crimea_area
		}
	}

	option = {
		name = flavor_gen.3.a
		historical_option = yes
		custom_tooltip = flavor_gen.3.a.tt

		c:TUR = {
			trigger_event_silently = { id = flavor_gen.4 days = 23 }
		}
	}
	option = {
		name = flavor_gen.3.b
		add_prestige = prestige_extreme_penalty
	}
}
```