## flavor_sco.1501 斯昆石事件

**时间范围**  
该事件为一次性事件，无具体时间范围限制，触发后即失效。

**触发条件**  
- 事件为一次性触发（`fire_only_once = yes`）。
- 具体触发条件未在代码中明确给出，通常由游戏引擎在特定情境下自动触发。

**关键效果**  
- **选项 A**（`flavor_sco.1501.a`）：
  - 减少大量正统性（`add_legitimacy = legitimacy_severe_penalty`）。
  - 减少大量威望（`add_prestige = prestige_severe_penalty`）。

**背景介绍**  
斯昆石（Stone of Scone），又称命运之石，是苏格兰历史上的重要象征，传统上用于苏格兰国王的加冕典礼。1296年，英格兰国王爱德华一世在入侵苏格兰后夺取了斯昆石，并将其运至威斯敏斯特教堂，此后长期作为英格兰王座的一部分。这一事件象征着英格兰对苏格兰的征服与控制，对苏格兰的民族认同和王权合法性造成了深远打击。游戏中该事件可能模拟了英格兰在控制苏格兰后，因占有这一圣物而面临的合法性争议与声望损失。

**完整事件代码**
```plaintext
flavor_sco.1501 = { #England gets notified about Stone of Scone
#	type = country_event
#	title = flavor_sco.1501.title
#	desc = flavor_sco.1501.desc
#
#	fire_only_once = yes
#
#	option = {
#		name = flavor_sco.1501.a
#		add_legitimacy = legitimacy_severe_penalty
#		add_prestige = prestige_severe_penalty
#	}
#}
```