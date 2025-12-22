## flavor_boh.52 维佐维采的沼泽怪物

**时间范围**：1400.1.1 - 1600.1.1，每月 1% 概率触发

**触发条件**：
- 拥有维佐维采（Vizovice）地区

**关键效果**：
- **选项 A** (`flavor_boh.52.a`)：
  - 减少 3 倍规模的金币
  - 增加少量稳定度
  - 增加农民阶层少量满意度

- **选项 B** (`flavor_boh.52.b`)：
  - 减少少量稳定度
  - 大幅降低农民阶层满意度

**背景介绍**：
在15至17世纪的波希米亚，维佐维采地区流传着关于“沼泽怪物”的民间传说。当地农民报告在沼泽地带目击到神秘生物，引发了社区的恐惧与不安。作为统治者，你需要决定如何应对这一事件：是投入资源安抚民众并调查传闻，还是忽视这些“无稽之谈”，这可能激怒依赖土地的农民阶层。该事件反映了中世纪晚期民间传说对地方治理和社会稳定的潜在影响。

**完整事件代码**：
```pdx
flavor_boh.52 = { # The Swamp Monster of Vizovice
	type = country_event
	title = flavor_boh.52.title
	desc = flavor_boh.52.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BOH
		from = 1400.1.1
		to = 1600.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:vizovice
	}

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_boh.52.a
		change_gold_effect = { scale = -3 }
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_bonus }
	}

	option = {
		name = flavor_boh.52.b
		add_stability = stability_mild_penalty
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_extreme_penalty }
	}
}
```