## [flavor_fra.8] 法兰西学术院

### 时间范围
1636.1.1 - 1650.1.1，每月 5% 概率触发

### 触发条件
- 人物 `cardinal_richelieu` 必须存活。

### 关键效果
- **选项 A (flavor_fra.8.a) - 历史选项**
  - 为你的国家添加一个名为 `fra_academie_francaise` 的修正，持续 10 年。
  - 减少 5.00 倍数的黄金。
  - 为 `french` 文化添加 `cultural_influence_extreme_bonus` 文化影响力。
  - 设置变量 `academie_francaise_built = 1`。

- **选项 B (flavor_fra.8.b)**
  - 增加 `stability_mild_bonus` 的稳定度。

### 背景介绍
该事件模拟了法兰西学术院的建立。法兰西学术院由红衣主教黎塞留于1635年创立，旨在规范和保护法语，是法国最重要的文化机构之一。此事件反映了法国在17世纪上半叶对文化软实力和国家声望的投资。

### 完整事件代码
```plaintext
flavor_fra.8 = { # Academie Française
	type = country_event
	title = flavor_fra.8.title
	desc = flavor_fra.8.desc
	historical_info = flavor_fra.8.historical_info

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_books.dds"
	fire_only_once = yes
	dynamic_historical_event = {
		tag = FRA
		from = 1636.1.1
		to = 1650.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		character:cardinal_richelieu ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		character:cardinal_richelieu ?= {
			is_alive = yes
		}
	}

	option = {
		name = flavor_fra.8.a
		historical_option = yes
		add_country_modifier = { modifier = fra_academie_francaise years = 10 mode = add }
		change_gold_effect = { scale = -5.00 }
		culture:french = {
			add_cultural_influence = cultural_influence_extreme_bonus
		}
		set_variable = { name = academie_francaise_built value = 1 }
	}
	option = {
		name = flavor_fra.8.b
		add_stability = stability_mild_bonus
	}
}
```