## flavor_byz.1201 拜占庭-奥斯曼联姻

**时间范围**：无明确起止日期（`from`/`to`未定义），事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**：
- 事件为一次性国家事件。
- 触发时需满足：
  - 存在角色 `byz_theodora_kantakouzene`（拜占庭的狄奥多拉·坎塔库泽娜）。
  - 存在国家 `TUR`（奥斯曼）的统治者或摄政。

**关键效果**：
- **选项 A (历史选项)**：
  - 使奥斯曼统治者/摄政（`orhan_scope`）与拜占庭的狄奥多拉·坎塔库泽娜（`theodora_scope`）结婚。
  - 拜占庭（`BYZ`）与奥斯曼（`TUR`）互相移除敌对关系。
  - 触发后续事件 `flavor_byz.1202`。
  - 奥斯曼与拜占庭建立同盟。
  - 双方获得互相的“王朝盟友”好感度修正。
- **选项 B**：
  - 奥斯曼对拜占庭增加“恼怒”好感度修正。
  - 触发拜占庭的后续事件 `flavor_byz.1203`。

**背景介绍**：
该事件模拟了14世纪拜占庭帝国与奥斯曼帝国之间的一次重要政治联姻。拜占庭皇帝约翰六世·坎塔库泽诺斯将其女狄奥多拉·坎塔库泽娜许配给奥斯曼苏丹奥尔汗一世，旨在通过联姻巩固两国关系，换取和平或军事支持，以应对拜占庭当时的内外危机。这一联姻是拜占庭晚期外交中利用皇室婚姻维系生存的典型策略。

**完整事件代码**：
```pdx
flavor_byz.1201 = { #
	type = country_event
	title = flavor_byz.1201.title
	desc = flavor_byz.1201.desc

	fire_only_once = yes
	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		character:byz_theodora_kantakouzene ?= {
			save_scope_as = theodora_scope
		}
		c:TUR.ruler_or_regent ?= {
			save_scope_as = orhan_scope
		}
	}

	option = {
		name = flavor_byz.1201.a
		historical_option = yes

		scope:orhan_scope = {
			marry_character = scope:theodora_scope
		}
		c:BYZ = {
			remove_rival = c:TUR
			trigger_event_non_silently = { id = flavor_byz.1202 }
		}
		remove_rival = c:BYZ
		create_alliance = { target = c:BYZ }
		add_opinion_mutual_effect = {
			target = c:BYZ
			modifier = opinion_dynastic_allies
		}
	}

	option = {
		name = flavor_byz.1201.b
		add_opinion = { target = c:BYZ modifier = opinion_irritated }
		c:BYZ = {
			trigger_event_non_silently = { id = flavor_byz.1203 }
		}
	}
}
```