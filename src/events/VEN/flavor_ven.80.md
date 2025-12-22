## flavor_ven.80 神圣干预

**时间范围**：1340.1.1 - 1350.1.1（每月 10% 概率触发）

**触发条件**：
- 国家拥有威尼斯（Venice）地区。

**关键效果**：
- **选项 A** (`flavor_ven.80.a`)：
  - 获得少量威望惩罚 (`prestige_weak_penalty`)。
  - 增加教士阶层少量满意度 (`estate_satisfaction_mild_bonus`)。
- **选项 B** (`flavor_ven.80.b`)：
  - 获得少量威望奖励 (`prestige_weak_bonus`)。
  - 减少教士阶层少量满意度 (`estate_satisfaction_mild_penalty`)。

**背景介绍**：
在14世纪中叶，威尼斯共和国正处于其海上贸易帝国扩张的关键时期。作为地中海贸易的中心，威尼斯的社会稳定与各阶层，尤其是与教会的关系至关重要。此事件模拟了威尼斯统治者在处理与当地教会势力关系时可能面临的抉择，反映了世俗权力与宗教影响力之间的微妙平衡。

**完整事件代码**：
```plaintext
flavor_ven.80 = { #Divine Intervention
	type = country_event
	title = flavor_ven.80.title
	desc = flavor_ven.80.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1340.1.1
		to = 1350.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:venice
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:venice = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_ven.80.a
		add_prestige = prestige_weak_penalty
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}

	option = {
		name = flavor_ven.80.b
		add_prestige = prestige_weak_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}
}
```