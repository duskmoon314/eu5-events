## [flavor_hab.1401] 乌尔里希·冯·艾钦宣布支持叛军

### 时间范围
- **起始日期**：1440.1.1
- **结束日期**：1475.1.1
- **触发概率**：每月 20% 概率

### 触发条件
- 存在任意叛军，且其 `rebel_name_key` 为 `mailberger_noble_rebels`（即“迈尔贝格贵族叛军”）。

### 关键效果
**选项 A：`flavor_hab.1401.a`**
- **历史选项**：是
- 将创建的角色 `target_rebel`（乌尔里希·冯·艾钦）的效忠对象变更为 `target_mailberger_noble_rebels`（迈尔贝格贵族叛军）。

**选项 B：`flavor_hab.1401.b`**
- 减少 `legitimacy_mild_penalty` 数量的正统性。
- 减少相当于当前月度收入 2 倍的金币。

### 背景介绍
此事件模拟了15世纪中叶哈布斯堡王朝统治下的奥地利地区，贵族阶层与中央王权之间的紧张关系。乌尔里希·冯·艾钦作为一位具有影响力的贵族，在迈尔贝格贵族叛乱期间选择公开支持叛军，反映了当时地方贵族为维护自身特权、对抗君主集权而采取的典型行动。这一事件是奥地利早期近代史上贵族叛乱与中央整合冲突的一个缩影。

### 完整事件代码
```plaintext
flavor_hab.1401 = { #Ulrich von Eyczing declares for the rebels
	hide_portraits = yes
	type = country_event
	title = flavor_hab.1401.title
	desc = flavor_hab.1401.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1440.1.1
		to = 1475.1.1
		monthly_chance = 20
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		create_character = {
			first_name = name_ulrick
			last_name = von_eyczing
			birth_date = 1395.1.1 #unknown
			birth_location = location:hollabrunn
			culture = culture:danube_bavarian
			adm = 53
			dip = 42
			mil = 81
			estate = estate_type:nobles_estate
			save_scope_as = target_rebel
		}

		random_rebel = {
			limit = {
				rebel_name_key = mailberger_noble_rebels
			}
			save_scope_as = target_mailberger_noble_rebels
			add_rebel_progress = rebel_progress_mild_penalty
		}
	}

	trigger = {
		any_rebel = {
			rebel_name_key = mailberger_noble_rebels
		}
	}

	option = {
		name = flavor_hab.1401.a
		historical_option = yes

		scope:target_rebel = {
			change_character_allegiance = scope:target_mailberger_noble_rebels
		}
	}

	option = {
		name = flavor_hab.1401.b

		add_legitimacy = legitimacy_mild_penalty
		change_gold_effect = { scale = -2 }
	}
}
```