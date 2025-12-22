## [flavor_tur.62] 隐藏的语言

### 时间范围
**1437.1.1 - 1737.1.1**，每月有 **5%** 的概率触发。

### 触发条件
- 国家拥有变量 `dilsiz`。
- 国家拥有统治者。

### 关键效果
**选项 A：`flavor_tur.62.a`**
- **历史选项**：是。
- 触发自定义提示 `flavor_tur.62.tt`。
- 在 **100 至 200 天** 后，非静默地触发事件 `flavor_tur.86`。

**选项 B：`flavor_tur.62.b`**
- 国家统治者获得 **3** 点军事能力。

### 背景介绍
此事件涉及奥斯曼帝国（TUR）内部一种被称为“隐藏的语言”的体系或传统，可能与宫廷、军事或秘密组织有关。事件在1437年至1737年间随机发生，反映了帝国历史上特定制度或人物关系的演变。选择历史选项将引导至后续相关事件，而另一选项则直接增强统治者的军事才能。

### 完整事件代码
```pdx
flavor_tur.62 = { #The Hidden Language
	type = country_event
	title = flavor_tur.62.title
	desc = flavor_tur.62.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.62.historical_info


	trigger = {

		has_variable = dilsiz

		has_ruler = yes

	}

	immediate = {
		root.ruler = { save_scope_as = target_ruler }

		root.ruler = {
			set_variable = ruler_at_time_of_tur_62
		}
	}

	option = {
		name = flavor_tur.62.a
		historical_option = yes
		custom_tooltip = flavor_tur.62.tt

		root = {
			trigger_event_non_silently = {
				id = flavor_tur.86
				days = { 100 200 }
			}
		}
	}
	option = {
		name = flavor_tur.62.b

		root.ruler = {
			add_mil = 3
		}
	}
}
```