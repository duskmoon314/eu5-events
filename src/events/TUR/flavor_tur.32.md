## flavor_tur.32 奥斯曼之梦

### 时间范围
1400.1.1 - 1437.1.1，每月 10% 概率触发

### 触发条件
- 事件仅对国家 `TUR`（奥斯曼）有效。
- 事件在指定时间范围内随机触发，且仅能触发一次。

### 关键效果
**选项 A (历史选项)**
- 获得少量威望加成 (`add_prestige = prestige_mild_bonus`)。

**选项 B**
- 当前统治者获得一个持续5年的角色修正 (`osmans_dream_modifier`)，若已存在则叠加并延长持续时间。

### 背景介绍
此事件描绘了奥斯曼帝国早期，其奠基者奥斯曼一世（或其后继者）所经历的一个具有象征意义的梦境。在奥斯曼传统叙事中，“奥斯曼之梦”是一个著名的预言性异象，预示着奥斯曼家族将建立横跨欧亚的伟大帝国。该事件反映了早期奥斯曼统治者如何利用此类传说来巩固其统治合法性、激励追随者，并为未来的扩张提供精神动力。

### 完整事件代码
```plaintext
flavor_tur.32 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.32.title
	desc = flavor_tur.32.desc

	historical_info = flavor_tur.32.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1400.1.1
		to = 1437.1.1
		monthly_chance = 10
	}

	immediate = {
		character:tur_osman = { save_scope_as = target_character }
	}

	option = {
		name = flavor_tur.32.a
		historical_option = yes
		add_prestige = prestige_mild_bonus
	}

	option = {
		name = flavor_tur.32.b

		ruler = {
			add_character_modifier = {
				modifier = osmans_dream_modifier
				years = 5
				mode = add_and_extend
			}
		}
	}
}
```