## flavor_pap.29 新历法——格雷戈里历

### 时间范围
1582.1.1 - 1630.1.1（每月 1% 概率）

### 触发条件
- 国家拥有君主
- 国家拥有变量 `pap_reformed_calendar`

### 关键效果
**选项：** `flavor_pap.29.a`
- 获得大量威望
- 获得大量研究进度
- 主流文化获得大量文化影响力
- 社会价值观向“创新”方向小幅移动

### 背景介绍
此事件模拟了教皇国在1582年推行格雷戈里历（即现今通用的公历）的历史进程。该历法由教皇格里高利十三世颁布，旨在修正儒略历累积的日期误差，其改革包括调整闰年规则和直接跳过10天以对齐天文年。这一举措最初主要在天主教国家被采纳，并逐渐成为国际标准，体现了教皇国在宗教与科学事务上的权威与影响力。

### 完整事件代码
```txt
flavor_pap.29 = { #Inter Gravissimas – The New Calendar
	type = country_event
	title = flavor_pap.29.title
	desc = flavor_pap.29.desc

	fire_only_once = yes

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= {
			save_scope_as = target_ruler
		}
	}

	historical_info = flavor_pap.29.historical_info

	dynamic_historical_event = {
		tag = PAP
		from = 1582.1.1
		to = 1630.1.1
		monthly_chance = 1
	}

	trigger = {
		has_ruler = yes
		has_variable = pap_reformed_calendar
	}

	option = {
		name = flavor_pap.29.a
		add_prestige = prestige_severe_bonus
		add_research_progress = research_progress_severe_bonus
		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
		}
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_right }
	}

	after = {
		remove_variable = pap_reformed_calendar
	}
}
```