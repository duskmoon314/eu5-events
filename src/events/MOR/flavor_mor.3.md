## [flavor_mor.3] 穆罕默德·贾祖里的祈祷书

### 时间范围
**1415.1.1 - 1485.1.1**，每月 1% 概率触发。

### 触发条件
- 人物 `muhammad_al_jazuli_script` 存活，且其拥有者为当前国家。
- 当前国家未处于战争状态。
- 当前国家未处于破产状态。

### 关键效果
**选项 A (flavor_mor.3.a)**
- 在首都创建一件艺术品：
  - 艺术家：`muhammad_al_jazuli_script`
  - 类型：祈祷书 (`work_of_art_type:prayer_book`)
  - 关键标识：`dalai_al_khayarat`
  - 基础质量：55
  - 质量加成：
    1. 国家威望 (`root.prestige`) 除以 5（取整）。
    2. 国家艺术家数量 (`root.num_artists`)，上限为 10。
    3. 艺术家技能 (`character:muhammad_al_jazuli_script.artist_skill`) 乘以 10（取整）。
- 效果：消耗 3 倍规模的金钱。

**选项 B (flavor_mor.3.b)**
- 对本国文化施加极端负面文化影响 (`cultural_influence_extreme_penalty`)。

### 背景介绍
此事件涉及15世纪摩洛哥苏菲派学者、诗人穆罕默德·贾祖里（Muhammad al-Jazuli）。他是著名的苏菲派教团贾祖里教团的创始人，其著作《祈祷的瑰宝》（Dalāʼil al-Khayrāt）是一部广泛流传的祈祷文集，在伊斯兰世界，特别是北非和马格里布地区影响深远。事件模拟了国家在和平与稳定时期，选择资助这位学者创作其传世之作，或是因忽视其文化影响力而面临文化衰退的抉择。

### 完整事件代码
```plaintext
flavor_mor.3 = {
	type = country_event

	title = flavor_mor.3.title
	desc = flavor_mor.3.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1415.1.1
		to = 1485.1.1
		monthly_chance = 1
	}

	trigger = {
		character:muhammad_al_jazuli_script ?= {
			is_alive = yes
			owner = root
		}
		at_war = no
		is_during_bankruptcy = no
	}

	immediate = {
		location:mecca = { save_scope_as = target_location }
		character:muhammad_al_jazuli_script = { save_scope_as = target_character }
		ruler_or_regent ?= { save_scope_as = target_character2 }

	}

	option = {
		name = flavor_mor.3.a
		capital = {
			create_art = {
				artist = character:muhammad_al_jazuli_script
				quality = {
					value = 55
					add = {
						value = root.prestige
						divide = 5
						round = yes
					}
					add = {
						value = root.num_artists
						max = 10
					}
					add = {
						value = character:muhammad_al_jazuli_script.artist_skill
						multiply = 10
						round = yes
					}
				}
				type = work_of_art_type:prayer_book
				key = dalai_al_khayarat
			}
		}
		change_gold_effect = { scale = -3 }
	}

	option = {
		name = flavor_mor.3.b
		culture = {
			add_cultural_influence = cultural_influence_extreme_penalty
		}
	}
}
```