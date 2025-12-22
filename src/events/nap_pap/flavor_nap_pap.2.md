## [flavor_nap_pap.2] 揭露《君士坦丁赠礼》

**时间范围**：无明确时间范围（事件由特定条件触发，无 `from` 和 `to` 限制）

**触发条件**：
- 角色洛伦佐·瓦拉（`scope:lorenzo_valla_scope`）存活（`is_alive = yes`）且其所有者（`owner`）为当前国家（`ROOT`）。

**关键效果**：
- **选项 A（发布）**：
  - 设置国家标志 `nap_exposed_donation_of_constantine = yes`。
  - 触发教宗国（`c:PAP`）的事件 `flavor_nap_pap.3`（非静默触发）。
  - 自定义提示：增加改革意愿（`custom_tooltip = NAP_increase_reform_desire`）。
- **选项 B（不发布）**：
  - 国家声望遭受严重惩罚（`add_prestige = prestige_severe_penalty`）。

**背景介绍**：
该事件基于文艺复兴时期人文主义者洛伦佐·瓦拉对《君士坦丁赠礼》的揭露。瓦拉通过文献考证，证明这份声称罗马皇帝君士坦丁一世将西罗马帝国统治权赠予教宗的文件是伪造的，这一发现动摇了教廷世俗权力的合法性基础，为宗教改革提供了重要依据。事件反映了人文主义学术对中世纪教权体系的挑战。

**完整事件代码**：
```plaintext
flavor_nap_pap.2 = { #Exposee on Donation of Constantine is done
	type = country_event
	title = flavor_nap_pap.2.title
	desc = flavor_nap_pap.2.desc
	historical_info = flavor_nap_pap.2.historical_info

	trigger = {
		scope:lorenzo_valla_scope = {
			is_alive = yes
			owner = ROOT
		}
	}

	option = {
		name = flavor_nap_pap.2.a #publish it

		nap_exposed_donation_of_constantine = yes

		c:PAP = {
			trigger_event_non_silently = flavor_nap_pap.3
		}

        custom_tooltip = NAP_increase_reform_desire
	}

	option = {
		name = flavor_nap_pap.2.b

		add_prestige = prestige_severe_penalty
	}
}
```