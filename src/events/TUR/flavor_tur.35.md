## flavor_tur.35 奥斯曼早期扩张与贵族妥协

**时间范围**：1337.1.1 - 1437.1.1（每月 5% 概率触发）

**触发条件**：
- 国家处于和平状态。
- 未拥有君士坦丁堡（Constantinople）地区。
- 满足以下条件之一：
  - 贵族阶层（Nobles Estate）影响力 ≥ 35%。
  - 社会价值观“集权化 vs 去中心化” ≤ 10。
- 已授予“加齐特权”（Ghazi Privilege）给某个阶层。
- 国家拥有统治者，且该统治者拥有王朝。

**关键效果**：
- **选项 A (历史选项)**：
  - 声望：轻微惩罚。
  - 政府点数：轻微惩罚。
  - 贵族阶层满意度：极大提升。
- **选项 B**：
  - 贵族阶层满意度：极大惩罚。
  - 国家稳定度：微弱惩罚。

**背景介绍**：
在奥斯曼帝国早期（14世纪至15世纪初），帝国尚未征服君士坦丁堡。这一时期，中央苏丹的权力与地方军事贵族（尤其是拥有“加齐”头衔的边疆领主）的力量之间存在着微妙的平衡。为了维持内部稳定并推动对外扩张，苏丹常常需要与这些拥有强大军事和经济基础的贵族阶层进行协商或妥协。此事件模拟了苏丹在未进行战争时，面对贵族阶层压力或去中心化社会结构时，所做出的政治抉择——要么通过让步（授予特权或满足其要求）来换取支持，要么采取强硬态度并承受内部不满的后果。

**完整事件代码**：
```pdx
flavor_tur.35 = {
	type = country_event
	title = flavor_tur.35.title
	desc = flavor_tur.35.desc
	fire_only_once = yes

	dynamic_historical_event = {
		tag = TUR
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.35.historical_info

	trigger = {
		at_war = no
		NOT = {
			owns = location:constantinople
		}
		OR = {
			"estate_power(estate_type:nobles_estate)" >= 0.35
			societal_value:centralization_vs_decentralization <= 10
		}

		has_estate_privilege = estate_privilege:ghazi_privilege
		has_ruler = yes
		ruler = { has_dynasty = yes }
	}

	option = {
		name = flavor_tur.35.a
		historical_option = yes
		add_prestige = prestige_mild_penalty
		add_government_power = government_power_mild_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_bonus }
	}

	option = {
		name = flavor_tur.35.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }
		add_stability = stability_weak_penalty
	}
}
```