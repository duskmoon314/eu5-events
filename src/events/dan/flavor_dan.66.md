## [flavor_dan.66] 扩建哥本哈根船坞

### 时间范围
1600.1.1 - 1837.1.1（每月 1% 概率）

### 触发条件
- 拥有哥本哈根（kobenhavn）地区。
- 哥本哈根地区已建造建筑“哥本哈根船坞”（copenhagen_dockyard）。
- 国家社会价值观“陆军与海军对比”（land_vs_naval）大于 25。
- 每月水手收入大于 1。

### 关键效果
**选项 A**
- 消耗相当于 6 个月收入的水手。
- 获得“海军传统大幅增益”（navy_tradition_severe_bonus）。

**选项 B**
- 消耗相当于 6 个月收入的金币。
- 获得“海军传统大幅增益”（navy_tradition_severe_bonus）。

**选项 C**
- 获得“威望轻度惩罚”（prestige_mild_penalty）。

### 背景介绍
在17至19世纪，丹麦作为波罗的海的重要海上力量，其首都哥本哈根的船坞是国家海军实力的核心。随着海军战略地位的提升和海上贸易的扩张，扩建哥本哈根船坞以增强造船能力和海军实力，成为丹麦统治者面临的重要决策。此事件反映了丹麦在维持海军优势与平衡国家资源之间的战略抉择。

### 完整事件代码
```plaintext
flavor_dan.66 = { #Expanding the Copenhagen Dockyard
	type = country_event
	title = flavor_dan.66.title
	desc = flavor_dan.66.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = DAN
		from = 1600.1.1
		to = 1837.1.1
		monthly_chance = 1
	}

	trigger = {
		location:kobenhavn = {
			has_building = building_type:copenhagen_dockyard
		}
		owns = location:kobenhavn
		societal_value:land_vs_naval > 25
		monthly_sailors > 1
	}

	immediate = {
		location:kobenhavn = {
		save_scope_as = target_location
		}
	}

	option = {
		name = flavor_dan.66.a
		add_sailors = { value = monthly_sailors multiply = -6 }
		add_navy_tradition = navy_tradition_severe_bonus
	}

	option = {
		name = flavor_dan.66.b
		change_gold_effect = { scale = -6 }
		add_navy_tradition = navy_tradition_severe_bonus
	}

	option = {
		name = flavor_dan.66.c
		add_prestige = prestige_mild_penalty
	}
}
```