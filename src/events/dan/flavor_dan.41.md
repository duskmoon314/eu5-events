## [flavor_dan.41] 丹麦绘画黄金时代

**时间范围**：1800.1.1 - 1837.1.1 （每月 5% 概率）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 国家稳定度至少为 40（`stability >= 40`）。
- 国家未处于破产状态（`is_during_bankruptcy = no`）。
- 国家未发生任何活跃的灾难（`has_any_active_disaster = no`）。
- 国家未处于内战状态（`in_civil_war = no`）。

**关键效果**：
- **选项**：`flavor_dan.41.a`
  - 为国家的文化添加“文化影响力严重增益”（`add_cultural_influence = cultural_influence_severe_bonus`）。
  - 为国家的文化添加“文化传统严重增益”（`add_cultural_tradition = cultural_tradition_severe_bonus`）。

**背景介绍**：
此事件模拟了19世纪早期丹麦经历的“绘画黄金时代”。这一时期，丹麦在相对和平与稳定的国内环境下，文化艺术蓬勃发展，涌现出一批杰出的画家，如克里斯托弗·威廉·埃克斯贝尔和克里斯滕·克布克，他们的作品为丹麦乃至北欧的文化传统和影响力留下了深远印记。

**完整事件代码**：
```pdx
flavor_dan.41 = { #Danish Golden Age of Painting
	type = country_event
	title = flavor_dan.41.title
	desc = flavor_dan.41.desc
	image = "gfx/interface/illustrations/institutions/renaissance.dds"

	historical_info = flavor_dan.41.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = DAN
		from = 1800.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {
		at_war = no
		stability >= 40
		is_during_bankruptcy = no
		has_any_active_disaster = no
		in_civil_war = no
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_dan.41.a
		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
			add_cultural_tradition = cultural_tradition_severe_bonus
		}
	}
}
```