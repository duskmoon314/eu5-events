## flavor_cas.1801 公社派起义

**时间范围**：1500.1.1 - 1600.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家拥有变量 `repress_the_rebels`。
- 存在名为 `comuneros_rebels` 的叛军，且其叛军进度大于等于 0.5。

**关键效果**：
- **选项 A (历史选项)**：
  - 设置变量 `crush_the_rebels`。
  - 获得少量威望加成。
- **选项 B**：
  - 设置变量 `support_the_rebels`。
  - 承受严重的威望惩罚。
  - 承受严重的稳定度惩罚。

**背景介绍**：
该事件模拟了16世纪早期卡斯蒂利亚王国（后为西班牙）爆发的公社派起义。这是一场由城市公社（主要由市民和贵族组成）领导的、反对国王查理一世（神圣罗马帝国皇帝查理五世）中央集权政策和高额税收的广泛叛乱。起义者要求恢复地方传统权利和特权，是西班牙历史上一次重要的内部冲突，最终被王室军队镇压。

**完整事件代码**：
```plaintext
flavor_cas.1801 = { #The Comuneros Revolt rises up
	hide_portraits = yes
	type = country_event
	title = flavor_cas.1801.title
	desc = flavor_cas.1801.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		if = {
			limit = {
				NOT = {
					any_rebel = {
						rebel_name_key = comuneros_rebels
					}
				}
			}
			create_rebel = {
				category = estate
				name = comuneros_rebels
				save_scope_as = comuneros_rebels
				estate = burghers_estate
			}
		}
		else = {
			scope:comuneros_rebels ?= {
				add_rebel_progress = 0.5
			}
		}
	}

	trigger = {
		has_ruler = yes
		has_variable = repress_the_rebels
		any_rebel = {
			rebel_name_key = comuneros_rebels
			rebel_progress >= 0.5
		}
	}

	option = {
		name = flavor_cas.1801.a
		historical_option = yes

		set_variable = crush_the_rebels
		add_prestige = prestige_weak_bonus
	}
	option = {
		name = flavor_cas.1801.b

		set_variable = support_the_rebels
		add_prestige = prestige_severe_penalty
		add_stability = stability_severe_penalty
	}
}
```