## flavor_hab_tir.1001 蒂罗尔的问题婚姻

**时间范围**：无明确 `from` 与 `to` 日期限制，事件触发概率未指定（`monthly_chance` 未定义）。

**触发条件**：此事件代码未包含 `trigger` 字段，因此没有明确的游戏内条件（如控制特定地区、特定政府类型等）。它可能由其他机制或事件链调用。

**关键效果**：
- **选项 A** (`flavor_hab_tir.1001.a`)：
  - 效果：国家获得 `prestige_mild_penalty`（轻微的威望惩罚）。
  - 历史选项：未标记为 `historical_option = yes`。

**背景介绍**：该事件标题为“蒂罗尔的问题婚姻”，暗示了与蒂罗尔地区（历史上属于哈布斯堡王朝的重要领地）相关的贵族联姻或继承危机。事件描述和插图标签（“愤怒”、“室内”）指向一场可能发生在宫廷内部、涉及贵族阶层（`nobles_estate`）的紧张冲突或谈判，其结果通常伴随着国家威望的损失。

**完整事件代码**：
```txt
flavor_hab_tir.1001 = { #Tirols Troubled Marriage
	type = country_event
	title = flavor_hab_tir.1001.title
	desc = flavor_hab_tir.1001.desc
	#historical_info = flavor_hab_tir.1001.historical_info

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_hab_tir.1001.a
		
		add_prestige = prestige_mild_penalty
	}
}
```