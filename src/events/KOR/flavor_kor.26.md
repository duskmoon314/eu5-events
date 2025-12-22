## [flavor_kor.26] 大东法改革

**时间范围**：1608.1.1 - 1633.1.1（每月 10% 概率触发）

**触发条件**：
- 事件仅能触发一次。
- 动态历史事件，仅限国家标签为 `KOR`（朝鲜）的国家。
- 事件在指定时间范围内（1608年1月1日至1633年1月1日）随机发生。

**关键效果**：
- **选项 A (flavor_kor.26.a)**：
  - 解锁政府改革 `kor_daedongbeob`。
  - 立即采用政府改革 `kor_daedongbeob`。
  - 获得一笔金币，金额等于 `peasants_estate`（农民阶层）的基础税收值。
  - 使 `nobles_estate`（贵族阶层）的阶层满意度遭受严重惩罚。
- **选项 B (flavor_kor.26.b)**：
  - 解锁政府改革 `kor_daedongbeob`。

**背景介绍**：
此事件模拟了朝鲜王朝时期“大东法”（Daedongbeob）改革的推行。大东法是一项旨在改革土地税和贡赋制度的政策，试图将原本复杂多样的实物税统一为以大米缴纳，并调整征收体系，以减轻农民负担、稳定国家财政收入，并削弱地方豪强的势力。这一改革在光海君（Gwanghaegun）在位期间（1608-1623）被提出并部分推行，但过程充满波折，涉及复杂的中央与地方、王室与贵族之间的利益博弈。

**完整事件代码**：
```pdx
flavor_kor.26 = {
	type = country_event
	title = flavor_kor.26.title
	desc = flavor_kor.26.desc
	historical_info = flavor_kor.26.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1608.1.1
		to = 1633.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = exterior
		10 = angry
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		set_local_variable = {
			name = tax_gold_amount
			value = {
				value = estate_tax_base:peasants_estate
				multiply = 1
			}
		}
	}

	option = {
		name = flavor_kor.26.a

		unlock_government_reform_effect = {
			type = kor_daedongbeob
		}

		add_reform = government_reform:kor_daedongbeob

		add_gold = {
			value = local_var:tax_gold_amount
		}

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
	}

	option = {
		name = flavor_kor.26.b

		unlock_government_reform_effect = {
			type = kor_daedongbeob
		}
	}
}
```