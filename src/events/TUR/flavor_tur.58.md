## [flavor_tur.58] 死亡之岛

### 时间范围
1337.1.1 - 1437.1.1（每月 30% 概率触发）

### 触发条件
- 对威尼斯共和国（VEN）的战争分数 ≤ -0.01
- 每月水手收入 > 0.1
- 每月人力收入 > 0.1
- 本国宗教组为穆斯林（muslim）
- 威尼斯共和国（VEN）的宗教组为基督教（christian）

### 关键效果
**选项 A（历史选项）**
- 获得水手数 = 本国每月水手收入 × 1
- 获得人力 = 本国每月水手收入 × 1

**选项 B**
- 获得少量威望加成

### 背景介绍
该事件发生在奥斯曼帝国与威尼斯共和国在爱琴海及东地中海争夺霸权的历史背景下。事件标题“死亡之岛”可能指代双方在争夺关键岛屿（如克里特岛、塞浦路斯或爱琴海诸岛）控制权时爆发的激烈冲突，这些岛屿既是贸易要冲，也是军事据点，其争夺往往伴随着惨烈的海战与人员伤亡，对双方的海军力量和人力资源都造成了严峻考验。

### 完整事件代码
```txt
flavor_tur.58 = { #The Island of Death
	type = country_event
	title = flavor_tur.58.title
	desc = flavor_tur.58.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 30
	}

	historical_info = flavor_tur.58.historical_info

	trigger = {
		war_score_versus = {
			target = c:VEN
			value <= -0.01
		}

		monthly_sailors > 0.1
		monthly_manpower > 0.1

		religion.group = religion_group:muslim

		c:VEN = {
			religion.group = religion_group:christian
		}
	}


	immediate = {

		c:VEN = { save_scope_as = nemesis }

		add_stability = stability_mild_penalty
	}


	option = {
		name = flavor_tur.58.a
		historical_option = yes

		add_sailors = { value = root.monthly_sailors multiply = 1 }

		add_manpower = { value = root.monthly_sailors multiply = 1 }
	}


	option = {
		name = flavor_tur.58.b

		add_prestige = prestige_mild_bonus
	}
}
```