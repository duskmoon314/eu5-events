## flavor_brapru.14 柯尼斯堡市民反抗我们

**时间范围**：1640.1.1 - 1720.1.1（每月 5% 概率）

**触发条件**：
- 拥有柯尼斯堡地区。
- 拥有统治者。
- 政府类型为君主制。
- 柯尼斯堡地区的本地控制度大于 50%。
- 已拥有“绝对统治”思潮。
- 存在任意一个邻国，满足以下所有条件：
  - 该国对事件触发国的看法值低于 50。
  - 该国不是事件触发国的盟友。
  - 该国未与事件触发国处于战争状态。
  - 该国拥有统治者。
  - 该国不是附庸国。

**关键效果**：
- **选项 A (历史选项)**：
  - 柯尼斯堡地区所有属于事件触发国的市民阶层人口，获得“满意度终极惩罚”。
  - 柯尼斯堡地区的控制度获得“轻微增益”。
- **选项 B**：
  - 事件触发国获得“政府点数轻微惩罚”。
  - 柯尼斯堡地区所有属于事件触发国的市民阶层人口，获得“满意度终极奖励”。
  - 柯尼斯堡地区的控制度获得“严重惩罚”。

**背景介绍**：
在17至18世纪，随着绝对君主制在欧洲的兴起，中央集权与地方自治传统之间的冲突日益加剧。柯尼斯堡作为普鲁士的重要城市，其富裕的市民阶层（市民阶层）拥有悠久的自治传统和特权。当推行“绝对统治”思潮的君主试图加强对城市的控制、削弱地方特权时，引发了市民阶层的强烈不满和反抗。这一事件反映了近代早期欧洲国家构建过程中，中央权力扩张与地方势力维护自身权益之间的典型矛盾。

**完整事件代码**：
```pdx
flavor_brapru.14 = { #Königsberg Burghers rebell against us
	type = country_event
	title = flavor_brapru.14.title
	desc = flavor_brapru.14.desc
	historical_info = flavor_brapru.14.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1640.1.1
		to = 1720.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		random_neighbor_country = {
			limit = {
				root = { opinion = { target = prev value < 50 } }
				NOT = {	is_allied_with = { target = root } }
				NOT = {	is_at_war_with = root }
				has_ruler = yes
				is_subject = no
			}
			save_scope_as = some_neighbor_country
		}
	}


	trigger = {
		owns = location:konigsberg
		has_ruler = yes
		government_type = government_type:monarchy
		location:konigsberg = {
			local_control > 0.50
		}
		has_advance = absolute_rulership
		any_neighbor_country = {
			root = { opinion = { target = prev value < 50 } }
			NOT = { is_allied_with = { target = root } }
			NOT = {	is_at_war_with = root }
			has_ruler = yes
			is_subject = no
		}
	}
	option = {
		name = flavor_brapru.14.a
		historical_option = yes
		location:konigsberg = {
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:burghers
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_penalty
			}
			change_control = control_mild_bonus
		}
	}
	option = {
		name = flavor_brapru.14.b
		add_government_power = government_power_mild_penalty
		location:konigsberg = {
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:burghers
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_bonus
			}
			change_control = control_severe_penalty
		}
	}
}
```