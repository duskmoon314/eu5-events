## flavor_fra.533 弗勒里时期法兰西的海上发展

### 时间范围
- **起始日期**：1725.1.1
- **结束日期**：1750.1.1
- **触发概率**：每月 10% 概率

### 触发条件
事件仅在满足以下所有条件时可能触发：
- 国家拥有统治者。
- 国家未处于战争状态。
- 人物 `andre_hercule_fleury` 存活。
- 国家拥有以下所有修正：
  - `fra_fleury_ministry`
  - `fra_fleury_naval_reallocation`
  - `fra_fleury_national_road_project`

### 关键效果
事件提供两个选项：

1.  **法兰西的海上贸易从未如此繁荣！**
    - **历史选项**：是
    - 为国家添加修正 `fra_fleury_maritime_bonus`，持续15年。
    - AI选择此选项的概率权重为 55%。

2.  **弗勒里为法兰西带来了繁荣**
    - 为国家添加修正 `fra_fleury_france_land_prosperity`，持续15年。
    - AI选择此选项的概率权重为 45%。

### 背景介绍
在红衣主教安德烈-埃居勒·德·弗勒里担任路易十五首席大臣期间（1726-1743年），法国经历了一段相对和平与内部巩固的时期。弗勒里推行谨慎的财政政策，致力于发展经济、改善基础设施并重建海军。此事件反映了在其治理下，法国在海上贸易与国内繁荣之间取得的平衡与发展。

### 完整事件代码
```plaintext
flavor_fra.533 = { # Fleury Maritime Growth of France
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
 	title = flavor_fra.533.title
 	desc = flavor_fra.533.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1725.1.1
		to = 1750.1.1
		monthly_chance = 10
	}
	image = "gfx/interface/illustrations/institutions/global_trade.dds"
 	trigger = {
		has_ruler = yes
		at_war = no
		character:andre_hercule_fleury ?= {
			is_alive = yes
		}
		has_country_modifier = fra_fleury_ministry
		has_country_modifier = fra_fleury_naval_reallocation
		has_country_modifier = 	fra_fleury_national_road_project
 	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

    immediate = {
		
		ruler ?= {
            save_scope_as = fra_ruler
        }
		character:andre_hercule_fleury ?= {
			save_scope_as = target_character
		}
	}

 	option = { # France Maritime Trade has never been better!
		name = flavor_fra.533.a
		historical_option = yes
		add_country_modifier = { modifier = fra_fleury_maritime_bonus years = 15 mode = add }
		ai_chance = {
			factor = 0.55
		}
 	}

 	option = { # Fleury has brought prosperity to France
		name = flavor_fra.533.b
		add_country_modifier = { modifier = fra_fleury_france_land_prosperity years = 15 mode = add }
		ai_chance = {
			factor = 0.45
		}
 	}
}
```