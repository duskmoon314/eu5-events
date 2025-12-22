## [flavor_chi.47] 关键人物登场

**时间范围**：1784.1.1 - 1797.1.1，每月 25% 概率

**触发条件**：
- 事件仅能触发一次。
- 动态历史事件，限定国家标签为 `CHI`（中国）。

**关键效果**：
- **选项 A (flavor_chi.47.a)**：
  - 每年减少 1 金币收入。
  - 将创建的人物 `target_character` 移动至本国。
- **选项 B (flavor_chi.47.b)**：
  - 获得 `prestige_mild_penalty` 声望惩罚。
  - **隐藏效果**：静默杀死人物 `target_character`。

**背景介绍**：
此事件模拟了清朝乾隆末期（1784年至1797年间），一位具有科学家或艺术家背景的女性人物（王姓，名可能为“珍”或“宜”）的登场。她出生于上元地区，其才华可能为国家带来新的发展机遇，但朝廷面临是否接纳并资助她（选项A），还是因循守旧、拒绝变革并导致其才华被埋没（选项B）的抉择。这反映了当时社会对新兴人才与技术的矛盾态度。

**完整事件代码**：
```pdx
flavor_chi.47 = {
	type = country_event
	title = flavor_chi.47.title
	desc = flavor_chi.47.desc

	illustration_tags = {
		10 = interior
		10 = happy
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1784.1.1
		to = 1797.1.1
		monthly_chance = 25
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			estate = estate_type:burghers_estate
			first_name = name_zhen.name_yi2
			last_name = name_wang
			artist = scientist
			birth_location = location:shangyuan
			birth_date = 1768.1.1
			artist_skill = { 0.7 0.8 }
			female = yes
			create_in_limbo = yes
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_chi.47.a

		add_yearly_gold = -1
		scope:target_character = {
			move_country = ROOT
		}
	}

	option = {
		name = flavor_chi.47.b

		add_prestige = prestige_mild_penalty
		hidden_effect = {
			kill_character_silently = {
				target = scope:target_character
			}
		}
	}
}
```