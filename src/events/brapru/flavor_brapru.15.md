## flavor_brapru.15 约翰·克吕格尔与《虔诚歌集》

**时间范围**：1622.1.1 - 1660.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教为：路德宗（`religion = religion:lutheran`）
- 拥有柏林地区（`owns = location:berlin`）

**关键效果**：
- **选项 A**：
  - 获得宗教影响力轻度加成（`add_religious_influence = religious_influence_mild_bonus`）
  - 在首都创建一件艺术品：
    - 艺术家：事件创建的约翰·克吕格尔（`artist = scope:target_artist`）
    - 类型：赞美诗集（`type = work_of_art_type:hymnal`）
    - 品质：72
    - 关键标识：`praxis_pietatis_melica`

**背景介绍**：
该事件模拟了17世纪德国作曲家、管风琴家约翰·克吕格尔的登场及其代表作《虔诚歌集》的创作。克吕格尔长期担任柏林尼古拉教堂的乐监，他的音乐创作，尤其是为保罗·格哈特的赞美诗谱曲，对路德宗教堂音乐的发展产生了深远影响。《虔诚歌集》是巴洛克时期德国最重要的赞美诗集之一，收录了大量新创作的曲调，极大地丰富了路德宗的礼拜音乐。

**完整事件代码**：
```yaml
flavor_brapru.15 = { # Johann Crüger and Praxis Pietatis Melica
	type = country_event
	title = flavor_brapru.15.title
	desc = flavor_brapru.15.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1622.1.1
		to = 1660.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		create_character = {
			first_name = name_john
			last_name = cruger
			adm = 42
			dip = 57
			mil = 6
			birth_date = 1598.4.9
			birth_location = location:guben
			artist_skill = 0.78
			artist = composer
			estate = estate_type:burghers_estate
			save_scope_as = target_artist
		}
	}

	trigger = {
		religion = religion:lutheran
		owns = location:berlin
	}

	option = {
		name = flavor_brapru.15.a
		add_religious_influence = religious_influence_mild_bonus
		capital = {
			create_art = {
				artist = scope:target_artist
				type = work_of_art_type:hymnal
				quality = 72
				key = praxis_pietatis_melica
			}
		}
	}
}
```