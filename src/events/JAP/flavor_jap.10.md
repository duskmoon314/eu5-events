## flavor_jap.10 享保改革

**时间范围**：1720.1.1 - 1740.1.1，每月 2% 概率触发

**触发条件**：
- 国家拥有统治者（`has_ruler = yes`）。

**关键效果**：
- **选项 A** (`flavor_jap.10.a`)：将社会价值观“重商主义 vs 自由贸易”向右移动（即偏向重商主义）。
- **选项 B** (`flavor_jap.10.b`)：将社会价值观“质量 vs 数量”向左移动（即偏向数量）。
- **选项 C** (`flavor_jap.10.c`)：将社会价值观“资本经济 vs 传统经济”向左移动（即偏向传统经济）。

**背景介绍**：
享保改革是日本江户时代第八代将军德川吉宗在享保年间（1716-1736年）推行的一系列政治、经济和社会改革。面对幕府财政困难、米价波动和农村凋敝等问题，吉宗试图通过紧缩财政、鼓励农业生产、改革司法和稳定物价等措施来巩固幕府统治，振兴经济。这些改革标志着江户幕府中期重要的政策调整，对日本社会价值观和经济结构产生了深远影响。

**完整事件代码**：
```plaintext
flavor_jap.10 = { #Kyōhō Reforms
	type = country_event
	title = flavor_jap.10.title
	desc = flavor_jap.10.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1720.1.1
		to = 1740.1.1
		monthly_chance = 2
	}

	trigger = {
		has_ruler = yes
	}

	immediate = {
		ruler = { save_scope_as = target_character }
	}

	option = {
		name = flavor_jap.10.a
		change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_right }
	}
	option = {
		name = flavor_jap.10.b
		change_societal_value = { type = quality_vs_quantity value = societal_value_move_to_left }
	}
	option = {
		name = flavor_jap.10.c
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_left }
	}
}
```