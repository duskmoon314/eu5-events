## flavor_dan.52 新港运河

**时间范围**：1670.1.1 - 1837.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有哥本哈根（kobenhavn）地区
- 国家未处于战争状态

**关键效果**：
- **选项 A (历史选项)**：
  - 花费大量金钱（金币 -6）
  - 哥本哈根地区获得显著发展度提升（development_mild_bonus）与繁荣度大幅提升（prosperity_severe_bonus）
- **选项 B**：
  - 花费中等金钱（金币 -3）
  - 哥本哈根地区获得少量发展度提升（development_weak_bonus）与微弱繁荣度提升（prosperity_very_weak_bonus）
- **选项 C**：
  - 拒绝投资，国家威望受到轻微损失（prestige_mild_penalty）

**背景介绍**：
新港运河是哥本哈根历史上著名的港口与运河工程，始建于17世纪后期。该运河旨在改善城市的海运连接与商业活力，其沿岸色彩斑斓的房屋后来成为丹麦的文化标志。此事件反映了丹麦王国在和平时期对首都基础设施的投资决策，以及其对国家经济与城市发展的长远影响。

**完整事件代码**：
```pdx
flavor_dan.52 = { #The Nyhavn Canal
	type = country_event
	title = flavor_dan.52.title
	desc = flavor_dan.52.desc

	fire_only_once = yes

	historical_info = flavor_dan.52.historical_info

	dynamic_historical_event = {
		tag = DAN
		from = 1670.1.1
		to = 1837.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:kobenhavn
		at_war = no
	}

	immediate = {
		location:kobenhavn = {
		save_scope_as = target_location
		}
	}

	option = {
		name = flavor_dan.52.a
		historical_option = yes
		change_gold_effect = { scale = -6 }
		location:kobenhavn = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}

	option = {
		name = flavor_dan.52.b
		change_gold_effect = { scale = -3 }
		location:kobenhavn = {
			change_development = development_weak_bonus
			change_prosperity = prosperity_very_weak_bonus
		}
	}

	option = {
		name = flavor_dan.52.c
		add_prestige = prestige_mild_penalty
	}
}
```