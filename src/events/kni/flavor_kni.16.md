## flavor_kni.16 骑士团转向私掠

**时间范围**：1550.1.1 - 1650.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有港口。
- 国家每月水手收入大于0。
- 国家拥有海军。
- 国家拥有马耳他地区。
- 国家月度收支为负（月度余额小于0）。

**关键效果**：
- **选项 A (flavor_kni.16.a) - 历史选项**
  - 获得 `prestige_mild_penalty` 声望修正。
  - 贵族阶层满意度增加 `estate_satisfaction_severe_bonus`。
  - 贵族阶层获得金钱：数额为国家月度总收入(`root.monthly_income_total`)的4倍。

- **选项 B (flavor_kni.16.b)**
  - 获得 `prestige_mild_bonus` 声望修正。
  - 贵族阶层满意度减少 `estate_satisfaction_severe_penalty`。
  - 贵族阶层失去金钱：数额为国家月度总收入(`root.monthly_income_total`)的4倍。

- **选项 C (flavor_kni.16.c)**
  - 获得 `prestige_severe_penalty` 声望修正。
  - 贵族阶层满意度增加 `estate_satisfaction_mild_bonus`。
  - 国家获得金钱：数额为 `change_gold_effect` 效果的2倍。
  - 贵族阶层获得金钱：数额为国家月度总收入(`root.monthly_income_total`)的2倍。

**背景介绍**：
在16至17世纪，驻扎于马耳他的医院骑士团（又称马耳他骑士团）面临着严峻的财政压力。由于失去了在罗德岛的收入来源，加之维护舰队和防御工事的开销巨大，骑士团的财政时常陷入困境。为了维持其在地中海的存在并继续对抗奥斯曼帝国，部分骑士团成员转向了被其对手视为“海盗行为”的私掠活动，劫掠穆斯林商船以获取财富。这一事件反映了骑士团在特定历史时期为求生存而采取的争议性策略。

**完整事件代码**：
```txt
flavor_kni.16 = { #The Knights Turn to Piracy
	type = country_event
	title = flavor_kni.16.title
	desc = flavor_kni.16.desc

	fire_only_once = yes

	historical_info = flavor_kni.16.historical_info

	dynamic_historical_event = {
		tag = KNI
		from = 1550.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	illustration_tags = {
        10 = armed
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:nobles background = pop_type:soldiers }
	}

	trigger = {
		has_ports = yes
		monthly_sailors > 0
		navy_size > 0
		owns = location:malta
		monthly_balance < 0
	}

	option = {
		name = flavor_kni.16.a
		historical_option = yes
		add_prestige = prestige_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_severe_bonus
		}
		"estate(estate_type:nobles_estate)" = {
			estate_add_gold = {
				value = {
					add = root.monthly_income_total
					multiply = 4
				}
			}
		}
	}

	option = {
		name = flavor_kni.16.b
		add_prestige = prestige_mild_bonus
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
		"estate(estate_type:nobles_estate)" = {
			estate_add_gold = {
				value = {
					add = root.monthly_income_total
					multiply = -4
				}
			}
		}
	}

	option = {
		name = flavor_kni.16.c
		add_prestige = prestige_severe_penalty
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
		change_gold_effect = { scale = 2 }
		"estate(estate_type:nobles_estate)" = {
			estate_add_gold = {
				value = {
					add = root.monthly_income_total
					multiply = 2
				}
			}
		}
	}
}
```