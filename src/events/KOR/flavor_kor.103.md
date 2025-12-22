## flavor_kor.103 士林派清洗与赵光祖登场

**时间范围**：1518.1.1 - 1520.1.1（每月 10% 概率）

**触发条件**：
- 国家拥有变量 `literati_purges`。
- 变量 `literati_purges` 的值等于 2。

**关键效果**：
- **选项 A (flavor_kor.103.a)**：
  - 增加政府权力极端惩罚。
  - 增加贵族阶层满意度（轻微增益）。
  - 增加神职人员阶层满意度（轻微增益）。
  - 减少市民阶层满意度（轻微惩罚）。
  - 历史选项：是
  - 效果：静默处死角色 `赵光祖`。

- **选项 B (flavor_kor.103.b)**：
  - 增加市民阶层满意度（轻微增益）。
  - 减少贵族阶层满意度（轻微惩罚）。
  - 减少神职人员阶层满意度（轻微惩罚）。

**背景介绍**：
此事件模拟了朝鲜王朝中宗时期（1506-1544年）的“己卯士祸”及其后续影响。士林派是当时以儒家学者为主的政治集团，与勋旧派存在激烈权力斗争。事件中，变量 `literati_purges` 记录了针对士林派的清洗次数。当清洗达到特定阶段（第二次）时，触发了改革派学者赵光祖（1482-1519年）的登场。赵光祖主张激进的儒家改革，其命运取决于君主的抉择：是选择支持传统贵族与士林派（选项A，导致其死亡），还是转而扶持新兴的市民阶层以制衡旧势力（选项B）。

**完整事件代码**：
```pdx
flavor_kor.103 = {
	type = country_event
	title = flavor_kor.103.title
	desc = flavor_kor.103.desc
	fire_only_once = yes
	trigger = {
		has_variable = literati_purges
		var:literati_purges = 2
	}
	dynamic_historical_event = {
		tag = KOR
		from = 1518.1.1
		to = 1520.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		remove_variable = literati_purges
		create_character = { #https://en.wikipedia.org/wiki/Jo_Gwang-jo
			first_name = name_gwang_jo
			last_name = name_jo
			birth_date = 1482.8.23
			birth_location = location:namgyeong
			script = kor_jo_gwang_jo
			save_scope_as = jo_gwang_jo
		}
	}
	option = {
		name = flavor_kor.103.a
		add_government_power = government_power_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		kill_character_silently = scope:jo_gwang_jo
	}
	option = {
		name = flavor_kor.103.b
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}
}
```