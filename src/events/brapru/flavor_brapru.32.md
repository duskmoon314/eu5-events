## [flavor_brapru.32] 宗教宽容法令

**时间范围**：无明确起止日期（无 `from` 和 `to` 字段），为静态事件。

**触发条件**：无明确 `trigger` 字段，通常由游戏内特定条件或脚本调用触发。

**关键效果**：
- **选项 A** (`flavor_brapru.32.a`)：
  - **历史选项**：是
  - 效果：执行 `toleranzedikt_effect`（宗教宽容法令效果）。
- **选项 B** (`flavor_brapru.32.b`)：
  - 效果：增加 `prestige_severe_penalty` 级别的威望惩罚。

**背景介绍**：该事件涉及一项关于宗教政策的法令。选项A代表颁布或支持一项旨在促进宗教宽容的官方法令，这通常与调和国内不同宗教团体关系、减少宗教冲突的政策相关。选项B则代表拒绝或反对此类政策，可能导致国家威望受损。

**完整事件代码**：
```plaintext
flavor_brapru.32 = {
	type = country_event
	title = flavor_brapru.32.title
	desc = flavor_brapru.32.desc
	historical_info = flavor_brapru.32.historical_info

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_brapru.32.a

		historical_option = yes

		toleranzedikt_effect = yes
	}

	option = {
		name = flavor_brapru.32.b

		add_prestige = prestige_severe_penalty
	}
}
```