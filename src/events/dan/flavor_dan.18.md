## flavor_dan.18 第谷·布拉赫登场

**时间范围**：1574年1月 - 1600年1月1日（每月 2% 概率触发）

**触发条件**：
- 控制隆德（`location:lund`）地区
- 控制哥本哈根（`location:kobenhavn`）地区

**关键效果**：
- **选项 A** (`flavor_dan.18.a`)：
  - 获得 `research_progress_severe_bonus`（研究进度大幅加成）
  - 在哥本哈根（`location:kobenhavn`）创建一件艺术作品：
    - 艺术家：事件创建的第谷·布拉赫
    - 品质：81
    - 类型：论文（`work_of_art_type:treatise`）
    - 关键标识：`astronomiae_instauratae_progymnasmata`

**背景介绍**：
此事件标志着丹麦天文学家第谷·布拉赫的登场。第谷·布拉赫是文艺复兴时期最重要的天文学家之一，以其精确的天文观测而闻名，这些观测为后来开普勒的行星运动定律奠定了基础。事件模拟了他在丹麦王室支持下，于哥本哈根等地进行科学研究的历史情景。

**完整事件代码**：
```pdx
flavor_dan.18 = { #Tycho Brahe
	type = country_event
	title = flavor_dan.18.title
	desc = flavor_dan.18.desc
	image = "gfx/interface/illustrations/institutions/scientific_revolution.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1574.1
		to = 1600.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_tycho
			last_name = Brahe
			adm = 43
			dip = 78
			mil = 18
			birth_date = 1546.12.14
			birth_location = location:lund
			estate = estate_type:nobles_estate
			culture = culture:danish
			artist_skill = 0.89
			artist = scientist
			save_scope_as = target_artist
			script = dan_brahe
		}
	}

	trigger = {
		owns = location:lund
		owns = location:kobenhavn
	}

	option = {
		name = flavor_dan.18.a
		add_research_progress = research_progress_severe_bonus
		location:kobenhavn = {
			create_art = {
				artist = scope:target_artist
				quality = 81
				type = work_of_art_type:treatise
				key = astronomiae_instauratae_progymnasmata
			}
		}
	}
}
```