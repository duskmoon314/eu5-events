## [flavor_kor.102] 士林之祸

**时间范围**：1502.1.1 - 1505.1.1（每月 10% 概率）

**触发条件**：
- 国家已拥有变量 `literati_purges`。
- 变量 `literati_purges` 的值等于 1。

**关键效果**：
- **选项 A** (`flavor_kor.102.a`)：
  - 获得大量政府权力惩罚。
  - 贵族、市民、教士阶层满意度小幅下降。
  - 静默处决角色 `李施爱`。
- **选项 B** (`flavor_kor.102.b`)：
  - 获得大量稳定度惩罚。

**背景介绍**：
此事件模拟了朝鲜王朝燕山君时期对士林派（儒生官僚集团）的迫害。燕山君在位期间，因与士林派在权力和理念上的冲突，发动了多次清洗，史称“士祸”。事件中登场的李施爱是当时卷入政治斗争的重要人物之一。该事件反映了王权与儒家官僚集团之间的紧张关系，以及内部清洗对国家治理造成的动荡。

**完整事件代码**：
```pdx
flavor_kor.102 = {
	type = country_event
	title = flavor_kor.102.title
	desc = flavor_kor.102.desc
	fire_only_once = yes
	trigger = {
		has_variable = literati_purges
		var:literati_purges = 1
	}
	dynamic_historical_event = {
		tag = KOR
		from = 1502.1.1
		to = 1505.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		change_variable = { name = literati_purges add = 1 }
		create_character = { #https://ko.wikipedia.org/wiki/%EC%9D%B4%EC%84%B8%EC%A2%8C
			first_name = name_se_jwa
			last_name = name_lee
			birth_date = 1445.1.1
			birth_location = location:gwangju
			script = lee_se_jwa
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_kor.102.a
		add_government_power = government_power_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
		kill_character_silently = scope:target_character
	}
	option = {
		name = flavor_kor.102.b
		add_stability = stability_extreme_penalty
	}
}
```