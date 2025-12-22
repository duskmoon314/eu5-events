## flavor_dan.13 牲畜贸易

**时间范围**：1540.1.1 - 1580.1.1（每月 2% 概率触发）

**触发条件**：
- 拥有科灵（Kolding）地区。

**关键效果**：
- **选项 A（历史选项）**：
  - 获得少量威望。
  - 获得国家修正“牲畜贸易的增长”，持续30年（若已有此修正则延长持续时间）。
- **选项 B**：
  - 损失少量威望。
  - 农民阶层满意度获得小幅提升。

**背景介绍**：
在16世纪中期，丹麦王国控制下的科灵地区因其地理位置和农业条件，成为重要的牲畜贸易中心。这一事件反映了当时丹麦通过发展牲畜贸易来增强国家经济实力与声望的历史进程，同时也展现了贸易发展可能带来的社会阶层关系变化。

**完整事件代码**：
```plaintext
flavor_dan.13 = { #Cattle Trade
	type = country_event
	title = flavor_dan.13.title
	desc = flavor_dan.13.desc
	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_livestock.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1540.1.1
		to = 1580.1.1
		monthly_chance = 2
	}

	trigger = {
		owns = location:kolding
	}

	option = {
		name = flavor_dan.13.a
		historical_option = yes

		add_prestige = prestige_mild_bonus
		add_country_modifier = { modifier = growth_of_the_cattle_trade years = 30 mode = add_and_extend }
	}

	option = {
		name = flavor_dan.13.b

		add_prestige = prestige_mild_penalty
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_bonus }
	}
}
```