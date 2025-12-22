## [flavor_kor.21] 朝鲜朋党事件

**时间范围**：1380.1.1 - 1821.1.1（每月 10% 概率）

**触发条件**：
- 国家拥有统治者 (`has_ruler = yes`)

**关键效果**：
- **选项 A** (`flavor_kor.21.a`)：
  - 非静默触发事件 `flavor_kor.20`

**背景介绍**：
此事件模拟了朝鲜王朝历史上可能出现的朋党（`bungdang`）政治现象。朋党通常指士大夫阶层内部因政见、地域或学派差异而形成的政治派系，对朝鲜中后期的政局产生了深远影响。事件通过触发后续事件来模拟朋党政治对国家治理的潜在影响。

**完整事件代码**：
```pdx
flavor_kor.21 = {
	hide_portraits = yes
	type = country_event
	title = flavor_kor.21.title
	desc = flavor_kor.21.desc

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		set_variable = kor_bungdang
		ruler = {
			save_scope_as = new_ruler
		}
	}

	illustration_tags = {
		10 = interior
		10 = regular
	}

	trigger = {
		has_ruler = yes
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1380.1.1
		to = 1821.1.1
		monthly_chance = 10
	}

	option = {
		name = flavor_kor.21.a

		trigger_event_non_silently = {
			id = flavor_kor.20
		}
	}
}
```