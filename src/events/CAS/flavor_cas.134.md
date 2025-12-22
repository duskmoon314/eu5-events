## flavor_cas.134 黄金世纪

### 时间范围
**1500.1.1 - 1836.1.1**（每月 10% 概率触发）

### 触发条件
- 国家已拥有 `spa_siglo_de_oro` 科技（或理念、进步）。

### 关键效果
**选项：** `flavor_cas.134.a`
- **历史选项：** 是
- 获得少量研究进度加成（`research_progress_mild_bonus`）。
- 社会价值观向“传统主义 vs 创新”的右侧移动（即更倾向于传统主义）。

### 背景介绍
该事件模拟了西班牙历史上著名的“黄金世纪”（Siglo de Oro），这是一个从16世纪持续到17世纪的文化、艺术和文学繁荣时期。在此期间，西班牙帝国国力达到顶峰，其影响力遍及全球，并在文学（如塞万提斯）、艺术（如埃尔·格列柯、委拉斯开兹）和戏剧领域取得了非凡成就。事件反映了这一时期社会在辉煌成就下，可能倾向于巩固传统价值观而非激进变革。

### 完整事件代码
```plaintext
flavor_cas.134 = { # Siglo de Oro
	type = country_event
	title = flavor_cas.134.title
	desc = flavor_cas.134.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1500.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	trigger = {
		has_advance = spa_siglo_de_oro
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_cas.134.a
		historical_option = yes
		add_research_progress = research_progress_mild_bonus
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}
	}
}
```