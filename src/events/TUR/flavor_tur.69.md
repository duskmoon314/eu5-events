## [flavor_tur.69] 伊斯兰教长

**时间范围**：1537.1.1 - 1637.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组
- 政府权力大于 80
- 拥有变量 `sheikh_ul_islam`
- 已拥有科技 `clergy_rights_laws_advance`

**关键效果**：
- **选项 A (历史选项)**：
  - 添加政策 `sheikh_ul_islam_policy`
  - 移除变量 `sheikh_ul_islam`
  - 获得 20 威望
- **选项 B**：
  - 添加政策 `strengthen_clergy_rights_policy`
  - 移除变量 `sheikh_ul_islam`
  - 社会价值观 `mysticism_vs_jurisprudence` 向右移动
- **选项 C**：
  - 添加政策 `separate_clergy_from_state_policy`
  - 增加 20 政府权力
  - 移除变量 `sheikh_ul_islam`

**背景介绍**：
该事件模拟了奥斯曼帝国（TUR）在16至17世纪期间，关于设立“伊斯兰教长”（Shaykh al-Islām）这一高级宗教职位的决策。伊斯兰教长是帝国最高的宗教权威，负责解释伊斯兰教法，并对苏丹的统治提供宗教合法性。此事件反映了奥斯曼帝国在中央集权过程中，如何处理国家与宗教机构之间的关系，以及如何在加强政府控制与维护宗教精英权利之间进行权衡。

**完整事件代码**：
```plaintext
flavor_tur.69 = { #Shaykh al-Islām
	type = country_event
	title = flavor_tur.69.title
	desc = flavor_tur.69.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1637.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.69.historical_info


	trigger = {

		religion.group = religion_group:muslim

		government_power > 80

		has_variable = sheikh_ul_islam

		has_advance = clergy_rights_laws_advance
	}

	option = {
		name = flavor_tur.69.a
		historical_option = yes

		add_policy = policy:sheikh_ul_islam_policy

		remove_variable = sheikh_ul_islam

		add_prestige = 20
	}

	option = {
		name = flavor_tur.69.b

		add_policy = policy:strengthen_clergy_rights_policy

		remove_variable = sheikh_ul_islam

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
	}

	option = {
		name = flavor_tur.69.c

		add_policy = policy:separate_clergy_from_state_policy

		add_government_power = 20

		remove_variable = sheikh_ul_islam
	}
}
```