## [flavor_nov.36] 诺夫哥罗德司法宪章

**时间范围**：1435.1.1 - 1470.1.1（每月 10% 概率触发）

**触发条件**：
- 国家已接纳“法制主义”制度。
- 国家尚未解锁 `novgorod_judicial_charter_policy` 政策。

**关键效果**：
- **选项 A (历史选项)**：
  - 实施诺夫哥罗德司法宪章政策。
- **选项 B**：
  - 获得少量稳定性加成。

**背景介绍**：
在15世纪中叶，随着法制主义思想的传播，诺夫哥罗德共和国面临着改革其传统法律体系的机会。这一时期，诺夫哥罗德的有识之士开始推动编纂更为系统的司法宪章，旨在明确市民权利、规范商业纠纷并加强共和国的法律权威。这一事件反映了诺夫哥罗德在保持其共和政体特色的同时，试图通过法律制度化来巩固内部治理与应对日益复杂的社会经济关系。

**完整事件代码**：
```plaintext
flavor_nov.36 = {
	type = country_event
	fire_only_once = yes
	title = flavor_nov.36.title
	desc = flavor_nov.36.desc
	dynamic_historical_event = {
		tag = NOV
		from = 1435.1.1
		to = 1470.1.1
		monthly_chance = 10
	}
	image = "gfx/interface/illustrations/institutions/legalism.dds"
	trigger = {
		has_embraced_institution = institution:legalism
		NOT = { has_unlocked_policy_trigger = { type = novgorod_judicial_charter_policy } }
	}
	immediate = {
		save_scope_as = target_country
		unlock_policy_effect = { type = novgorod_judicial_charter_policy }
	}
	#Implement [ShowPolicyNameWithNoTooltip('novgorod_judicial_charter_policy')].
	option = {
		name = flavor_nov.36.a
		historical_option = yes
		add_policy = policy:novgorod_judicial_charter_policy
	}
	#The old legal code works just fine.
	option = {
		name = flavor_nov.36.b
		add_stability = stability_mild_bonus
	}
}
```