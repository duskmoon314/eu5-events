## flavor_tur.144 谦逊之危

**时间范围**：1637.1.1 - 1837.1.1 (每月 5% 概率)

**触发条件**：
- 国家已解锁 `tulip_period` 科技。
- 国家主流宗教属于穆斯林宗教组。
- 国内存在基督教宗教组人口（占比大于0）。
- 国家拥有统治者，且统治者性别为男性。
- 社会价值观 `传统主义 vs 创新` 低于 50。
- 社会价值观 `灵性主义 vs 人文主义` 低于 50。
- 满足以下条件之一：
  - 拥有变量 `ottoman_imperial_harem`。
  - 拥有政策 `harem_policy`。
  - 拥有政策 `valide_sultan_court_policy`。

**关键效果**：

**选项 A (历史选项)**：
- 获得少量威望加成。
- 增加 `市民阶层` 阶层满意度 0.20。
- 减少 `神职人员阶层` 阶层满意度 0.20。
- 社会价值观 `外向 vs 内向` 向左（内向）轻微移动。

**选项 B**：
- 社会价值观 `神秘主义 vs 法学` 向右（法学）移动。
- 社会价值观 `外向 vs 内向` 向右（外向）小幅移动。
- 社会价值观 `灵性主义 vs 人文主义` 向左（灵性主义）轻微移动。
- 增加 `神职人员阶层` 阶层满意度 0.20。
- 减少 `市民阶层` 阶层满意度 0.20。
- 如果国家拥有政策 `public_harem_policy` 或 `powerful_harem_policy`，则添加政策 `secluded_harem_policy`。

**背景介绍**：
在奥斯曼帝国“郁金香时期”之后，随着社会逐渐开放，西方思想与生活方式开始渗透。帝国统治阶层内部出现了关于如何平衡传统伊斯兰价值观与新兴世俗化、现代化思潮的激烈辩论。这一事件反映了奥斯曼帝国在面对西方影响时，统治精英阶层在文化认同、社会价值观和宫廷政策上的分歧与抉择。

**完整事件代码**：
```pdx
flavor_tur.144 = { #Modesty in Peril
	type = country_event
	title = flavor_tur.144.title
	desc = flavor_tur.144.desc

	historical_info = flavor_tur.144.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_advance = tulip_period

		religion.group = religion_group:muslim

		"religion_group_percentage_in_country(religion_group:christian)" > 0

		has_ruler = yes

		ruler = { is_female = no }

		societal_value:traditionalist_vs_innovative < 50
		societal_value:spiritualist_vs_humanist < 50

		OR = {
			has_variable = ottoman_imperial_harem
			has_policy = harem_policy
		