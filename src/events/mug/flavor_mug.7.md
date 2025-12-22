## [flavor_mug.7] 曼萨卜达尔制度

### 时间范围
**1500.1.1 - 1821.1.1**（每月 2% 概率触发）

### 触发条件
- 国家已接纳 **专业军队** 制度。
- 国家已通过 **征兵法** 法律。

### 关键效果
**选项 A：`flavor_mug.7.a`**
- **历史选项**：是
- 解锁并启用政策 **曼萨卜达尔制度**。
- 国家稳定度 **大幅下降**。

**选项 B：`flavor_mug.7.b`**
- 若当前存在统治者，则其 **军事能力 +10**。
- 国家 **陆军传统** 小幅增加。

### 背景介绍
此事件模拟了莫卧儿帝国（MUG）在军事现代化进程中的一个关键决策点。随着专业军队制度的引入和征兵法的确立，帝国面临如何组织和管理其庞大军事精英阶层的问题。曼萨卜达尔制度是莫卧儿帝国特有的军事-行政体系，它将土地授予与军事义务挂钩，旨在创建一支忠诚且高效的军官阶层。选择推行此制度虽能强化中央对军队的控制，但重新分配土地和特权必然触动既得利益，引发贵族不满，导致政局动荡。而拒绝推行该制度，则意味着依靠统治者个人魅力和军事才能来维持军队的凝聚力与战斗力。

### 完整事件代码
```eu5
flavor_mug.7 = {
	type = country_event
	title = flavor_mug.7.title
	desc = flavor_mug.7.desc

	dynamic_historical_event = {
		tag = MUG
		from = 1500.1.1
		to = 1821.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	trigger = {
		has_embraced_institution = institution:professional_armies
		has_law = recruitment_law
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mug.7.a

		unlock_policy_effect = {
			type = mansabdar_system
		}
		add_policy = policy:mansabdar_system
		add_stability = stability_extreme_penalty
	}

	option = {
		name = flavor_mug.7.b

		ruler ?= {
			add_mil = 10
		}

		add_army_tradition = army_tradition_mild_bonus
	}
}
```