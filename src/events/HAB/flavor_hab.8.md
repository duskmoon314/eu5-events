## flavor_hab.8 梅尔克修道院改革

**时间范围**：1400.1.1 - 1430.1.1，每月 1% 概率触发

**触发条件**：
- 拥有梅尔克（melk）地区
- 国家宗教为天主教（catholic）

**关键效果**：
- **选项 A（历史选项）**：
  - 授予阶层特权：`austrian_monastery_reform_melk`
  - 设置变量：`grant_austrian_monastery_reform_melk`
  - 天主教改革欲望小幅降低（`reform_desire_weak_decrease`）
- **选项 B**：
  - 天主教改革欲望小幅增加（`reform_desire_weak_increase`）

**背景介绍**：
在15世纪初，神圣罗马帝国境内的修道院，特别是位于奥地利梅尔克的修道院，面临着纪律松弛和影响力下降的问题。为了应对这一挑战，一场旨在恢复修道生活严谨性、提升学术水平并加强教会权威的改革运动在梅尔克兴起。这场改革不仅关乎宗教生活的净化，也涉及教会与世俗权力的关系，其成功与否可能影响整个天主教世界的改革走向。

**完整事件代码**：
```plaintext
flavor_hab.8 = { #Monastery Reform of Melk
	type = country_event
	title = flavor_hab.8.title
	desc = flavor_hab.8.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		tag = TIR
		tag = STY
		from = 1400.1.1
		to = 1430.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	trigger = {
		owns = location:melk
		religion = religion:catholic
	}

	option = {
		name = flavor_hab.8.a
		historical_option = yes

		grant_estate_privilege = estate_privilege:austrian_monastery_reform_melk
		set_variable = grant_austrian_monastery_reform_melk
		religion:catholic = {
			add_reform_desire = reform_desire_weak_decrease
		}
	}

	option = {
		name = flavor_hab.8.b

		religion:catholic = {
			add_reform_desire = reform_desire_weak_increase
		}
	}
}
```