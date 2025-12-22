## [flavor_brapru.1401] 无忧宫建成与波茨坦

### 时间范围
1750.1.1 - 1837.1.1，每月 100% 概率触发

### 触发条件
- 国家拥有人物 `brapru_georg_von_knobelsdorff`，且该人物：
  - 属于当前国家
  - 存活
- 国家拥有省份 `potsdam`
- 省份 `sanssouci` 的总有效建筑等级大于 0
- 国家拥有统治者

### 关键效果
- **选项**：`flavor_brapru.1401.a`
  - 增加大量威望 (`prestige_severe_bonus`)

### 背景介绍
此事件标志着普鲁士王国在波茨坦地区的重要文化成就——无忧宫的建成。无忧宫是腓特烈大帝下令建造的洛可可式宫殿，由建筑师格奥尔格·冯·克诺贝尔斯多夫设计，成为普鲁士艺术与建筑发展的象征，并提升了普鲁士在欧洲的声望与影响力。

### 完整事件代码
```plaintext
flavor_brapru.1401 = { #Sanssouci finished and Potsdam
	hide_portraits = yes
	type = country_event
	title = flavor_brapru.1401.title
	desc = flavor_brapru.1401.desc
	historical_info = flavor_brapru.1401.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1750.1.1
		to = 1837.1.1
		monthly_chance = 100
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:potsdam = {
			save_scope_as = potsdam_province
		}
		character:brapru_georg_von_knobelsdorff = { save_scope_as = target_artist }
		ruler ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		character:brapru_georg_von_knobelsdorff ?= {
			owner = ROOT
			is_alive = yes
		}
		owns = location:potsdam
		total_effective_building_levels:sanssouci > 0
		has_ruler = yes
	}

	option = {
		name = flavor_brapru.1401.a
		add_prestige = prestige_severe_bonus
	}
}
```