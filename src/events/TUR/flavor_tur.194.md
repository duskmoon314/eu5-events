## [flavor_tur.194] 任命德劳格曼

### 时间范围
1444.1.1 - 1821.1.1（每月 2% 概率）

### 触发条件
- 国家主流文化为 `turkish_culture`（土耳其文化）
- 社会价值观 `individualism_vs_communalism`（个人主义 vs 集体主义）大于 30

### 关键效果
**选项 A：`flavor_tur.194.a`**
- 解锁针对非主流文化角色的互动 `tur_appoint_dragoman`（任命德劳格曼）
- 社会价值观 `individualism_vs_communalism`（个人主义 vs 集体主义）大幅向右移动（增加）

**选项 B：`flavor_tur.194.b`**
- 为当前主流文化添加 `cultural_influence_extreme_bonus`（极大的文化影响力加成）
- 获得 `prestige_extreme_bonus`（极大的威望加成）

### 背景介绍
在奥斯曼帝国时期，德劳格曼（Dragoman）是重要的翻译官和外交中介，尤其在处理与欧洲国家的事务中扮演关键角色。此事件反映了帝国在特定社会价值观（个人主义倾向增强）下，对非主流文化人才进行制度性吸纳的决策点，或是选择强化自身文化影响力与威望的路径。

### 完整事件代码
```pdx
flavor_tur.194 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.194.title
	desc = flavor_tur.194.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1444.1.1
		to = 1821.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		culture = culture:turkish_culture

		societal_value:individualism_vs_communalism > 30
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tur.194.a

		custom_tooltip = {
			text = tur_unlock_appoint_dragoman_interaction_for_non_primary_culture_characters
			unlock_character_interaction_effect = {
				type = tur_appoint_dragoman
			}
		}

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_large_move_to_right
		}
	}

	option = {
		name = flavor_tur.194.b

		culture ?= {
			add_cultural_influence = cultural_influence_extreme_bonus
		}

		add_prestige = prestige_extreme_bonus
	}
}
```