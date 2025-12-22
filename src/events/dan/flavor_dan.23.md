## flavor_dan.23 路德维格·霍尔堡登场

### 时间范围
- **起始日期**：1714年1月1日
- **结束日期**：1754年1月1日
- **触发概率**：每月 4% 概率

### 触发条件
- 国家拥有 `kobenhavn` 地区。
- 国家或其非宗主国附属国拥有 `bergen` 地区。
- `kobenhavn` 地区拥有建筑 `building_type:theater`（剧院）。

### 关键效果
- **历史选项**：`flavor_dan.23.a`
  - 国家文化获得文化传统 `cultural_tradition_mild_bonus`。
  - 在 `kobenhavn` 地区创建一件艺术品：
    - **艺术家**：事件创建的霍尔堡角色。
    - **质量**：84
    - **类型**：`work_of_art_type:play`（戏剧）
    - **关键标识**：`erasmus_montanus`

### 背景介绍
该事件模拟了丹麦-挪威启蒙时代的重要人物路德维格·霍尔堡的登场。霍尔堡出生于卑尔根，是剧作家、历史学家和哲学家，常被称为“丹麦文学之父”。他在哥本哈根活跃，其作品如《埃拉斯穆斯·蒙塔努斯》对斯堪的纳维亚文化产生了深远影响。事件反映了在首都拥有剧院的文化环境下，这位杰出作家的出现及其对国家文化传统的推动作用。

### 完整事件代码
```plaintext
flavor_dan.23 = { #Ludvig Holberg
	type = country_event
	title = flavor_dan.23.title
	desc = flavor_dan.23.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1714.1.1
		to = 1754.1.1
		monthly_chance = 4
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		create_character = {
			first_name = name_louis
			last_name = Holberg
			adm = 67
			dip = 68
			mil = 32
			birth_date = 1684.12.3
			birth_location = location:bergen
			artist_skill = 0.85
			artist = writer
			estate = estate_type:burghers_estate
			culture = culture:danish
			script = dan_ludvig_holberg
			save_scope_as = target_artist
		}
	}

	trigger = {
		owns = location:kobenhavn
		owns_or_non_sovereign_subject_owns = location:bergen
		location:kobenhavn = {
			has_building = building_type:theater
		}
	}

	option = {
		name = flavor_dan.23.a
		historical_option = yes

		culture = {
			add_cultural_tradition = cultural_tradition_mild_bonus
		}
		location:kobenhavn = {
			create_art = {
				artist = scope:target_artist
				quality = 84
				type = work_of_art_type:play
				key = erasmus_montanus
			}
		}
	}
}
```