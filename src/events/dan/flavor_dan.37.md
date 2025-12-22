## flavor_dan.37 汉萨同盟的衰落

**时间范围**：1337.1.1 - 1836.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有吕贝克（lubeck）地区
- 国家拥有汉堡（hamburg）地区

**关键效果**：
- **历史选项**：选择此选项将：
  - 获得相当于6倍规模的金币
  - 为市民阶层（burghers_estate）添加“极度满意”的满意度加成
  - 为国家添加名为“dan_defeated_hansa”的修正，持续10年（若已存在则延长持续时间）

**背景介绍**：
该事件模拟了历史上汉萨同盟的衰落过程。汉萨同盟是中世纪晚期由北德意志城镇商人组成的商业与政治联盟，曾主导波罗的海和北海的贸易。随着中央集权国家的兴起、新航路的开辟以及同盟内部矛盾的加剧，其影响力在近代早期逐渐衰退。此事件反映了控制其核心城市（如吕贝克和汉堡）的国家，如何通过削弱或整合同盟来获取经济利益并巩固对市民阶层的控制。

**完整事件代码**：
```plaintext
flavor_dan.37 = { #Decline of the Hanseatic League
	type = country_event
	title = flavor_dan.37.title
	desc = flavor_dan.37.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = DAN
		from = 1337.1.1
		to = 1836.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		owns = location:lubeck
		owns = location:hamburg
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_dan.37.a
		change_gold_effect = { scale = 6 }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_extreme_bonus }
		add_country_modifier = { modifier = dan_defeated_hansa years = 10	mode = add_and_extend }
	}
}
```