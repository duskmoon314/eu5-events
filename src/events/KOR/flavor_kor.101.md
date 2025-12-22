## flavor_kor.101 士林之祸

### 时间范围
**1497.1.1 - 1499.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
- 国家变量 `literati_purges` 不存在 **或** 其值等于 **0**。

### 关键效果
事件触发后，将立即：
1.  设置国家变量 `literati_purges = 1`。
2.  创建一位名为 **金馹孫 (Kim Il-son)** 的人物，其出生日期为 **1464.2.13**，出生地为 **大邱 (Taegu)**。该人物的行政、外交、军事能力值将在 **55 至 80** 之间随机生成。

**选项 A：`flavor_kor.101.a`**
- **效果**：
    - 政府权力：`government_power_extreme_penalty`（极端惩罚）。
    - 阶层满意度：
        - 贵族阶层：`estate_satisfaction_mild_bonus`（小幅增益）。
        - 教士阶层：`estate_satisfaction_mild_bonus`（小幅增益）。
        - 市民阶层：`estate_satisfaction_mild_penalty`（小幅惩罚）。
    - 处决新创建的人物 **金馹孫**。

**选项 B：`flavor_kor.101.b`**
- **效果**：
    - 政府权力：`government_power_extreme_penalty`（极端惩罚）。
    - 阶层满意度：
        - 市民阶层：`estate_satisfaction_mild_bonus`（小幅增益）。
        - 贵族阶层：`estate_satisfaction_mild_penalty`（小幅惩罚）。
        - 教士阶层：`estate_satisfaction_mild_penalty`（小幅惩罚）。

**选项 C：`flavor_kor.101.c`**
- **效果**：
    - 国家稳定度：`stability_extreme_penalty`（极端惩罚）。

### 背景介绍
此事件模拟了朝鲜王朝燕山君时期（1494-1506年在位）发生的“士祸”。燕山君统治期间，因与儒家学者（士林派）发生激烈冲突，先后发动了两次大规模的清洗与迫害，史称“戊午士祸”（1498年）和“甲子士祸”（1504年）。事件中，许多学者被处决或流放，反映了王权与士大夫阶层之间的紧张关系，以及朝鲜王朝内部的政治动荡。

### 完整事件代码
```plaintext
flavor_kor.101 = {
	type = country_event
	title = flavor_kor.101.title
	desc = flavor_kor.101.desc
	fire_only_once = yes
	trigger = {
		OR = {
			NOT = { has_variable = literati_purges }
			var:literati_purges = 0
		}
	}
	dynamic_historical_event = {
		tag = KOR
		from = 1497.1.1
		to = 1499.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_variable = { name = literati_purges value = 1 }
		create_character = { #https://ko.wikipedia.org/wiki/%EA%B9%80%EC%9D%BC%EC%86%90
			first_name = name_il_son
			last_name = name_kim
			birth_date = 1464.2.13
			birth_location = location:taegu
			script = kim_il_son
			save_scope_as = target_character
		}
		scope:target_character = {
			set_to_limited_random_stats = {
				max_adm = 80
				min_adm = 55
				max_dip = 80
				min_dip = 55
				max_mil = 80
				min_mil = 55
			}
		}
	}

	option = {
		name = flavor_kor.101.a
		add_government_power = government_power_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		kill_character = {
			target = scope:target_character
			reason = execution
		}
	}
	option = {
		name = flavor_kor.101.b
		add_government_power = government_power_extreme_penalty
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}
	option = {
		name = flavor_kor.101.c
		add_stability = stability_extreme_penalty
	}
}
```