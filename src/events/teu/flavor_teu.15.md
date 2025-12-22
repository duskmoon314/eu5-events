## [flavor_teu.15] 普鲁士编年史创作

### 时间范围
- **事件触发窗口**：无明确 `from` 与 `to` 日期限制，为常驻事件。
- **触发概率**：无 `monthly_chance` 设定，触发依赖条件满足。

### 触发条件
- **核心条件**：`scope:target_character` 所指的人物必须存活（`is_alive = yes`）。

### 关键效果
- **选项名称**：`flavor_teu.15.a`
- **效果**：
  1. 在首都创建一件艺术作品：
     - 作品键名：`chronik_des_land_preussens`
     - 类型：编年史（`work_of_art_type:chronicle`）
     - 艺术家：`scope:target_character`
     - 品质：基于局部变量 `work_of_art_quality`（随机值 60-70）
  2. 为国家文化添加轻微的文化影响力加成（`cultural_influence_mild_bonus`）。

### 背景介绍
此事件模拟了普鲁士地区（或相关文化区域）一位重要历史人物受命或自发编纂地方编年史的过程。在中世纪至近代早期，编年史的创作不仅是记录历史的重要手段，也是强化地区文化认同、宣扬统治合法性的关键文化工程。该事件通过艺术品的生成与文化影响力的提升，反映了此类文化项目对国家长期发展的积极影响。

### 完整事件代码
```pdx
flavor_teu.15 = {
	type = country_event
	title = flavor_teu.15.title
	desc = flavor_teu.15.desc

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		scope:target_character ?= {
			is_alive = yes
		}
	}

	immediate = {
		event_illustration_government_estate_effect = yes
		set_local_variable = {
			name = work_of_art_quality
			value = { 60 70 }
		}
		capital = {
			create_art = {
				artist = scope:target_character
				key = chronik_des_land_preussens
				quality = local_var:work_of_art_quality
				type = work_of_art_type:chronicle
			}
			work_of_art:chronik_des_land_preussens = {
				save_scope_as = target_work_of_art
			}
		}
	}

	option = {
		name = flavor_teu.15.a

		show_as_tooltip = {
			capital = {
				create_art = {
					artist = scope:target_character
					key = chronik_des_land_preussens
					quality = local_var:work_of_art_quality
					type = work_of_art_type:chronicle
				}
			}
		}
		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}
	}
}
```