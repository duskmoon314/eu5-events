## [flavor_tur.60] 内廷服务

**时间范围**：1437.1.1 - 1537.1.1，每月 5% 概率触发

**触发条件**：
- 国家已拥有 `janissaries_advance` 科技（或理念）。

**关键效果**：
- **选项 A (历史选项)**：
  - 设置变量 `enderun_interior_service` 值为 1。
  - 添加政府改革 `enderun_interior_service`。
  - 贵族阶层满意度降低 0.10。
- **选项 B**：
  - 社会价值观 `aristocracy_vs_plutocracy` 减少 5。
  - 贵族阶层满意度增加 0.10。
  - 国家稳定度增加 5。

**背景介绍**：
此事件反映了奥斯曼帝国（TUR）在15至16世纪期间，随着耶尼切里军团（Janissaries）制度的成熟，帝国中央集权与内廷官僚体系发展的一个关键节点。事件的核心在于是否正式确立“内廷服务”（Enderun Interior Service）这一政府改革，这涉及到帝国行政精英的选拔与培养方式，以及由此引发的贵族阶层权力平衡的变化。选择推行改革将加强中央对官僚系统的控制，但可能招致传统贵族的不满；而拒绝改革则可能安抚贵族，并推动社会价值观向非贵族精英倾斜，同时提升国家稳定。

**完整事件代码**：
```pdx
flavor_tur.60 = { #The Interior Service
	type = country_event
	title = flavor_tur.60.title
	desc = flavor_tur.60.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.60.historical_info


	trigger = {
		has_advance = janissaries_advance
	}

	option = {
		name = flavor_tur.60.a
		historical_option = yes

		set_variable = { name = enderun_interior_service value = 1 }
		add_reform = government_reform:enderun_interior_service

		add_estate_satisfaction = { type = estate_type:nobles_estate value = -0.10 }

	}
	option = {
		name = flavor_tur.60.b

		change_societal_value = { type = aristocracy_vs_plutocracy value = -5 }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = 0.10 }

		add_stability = 5
	}

}
```