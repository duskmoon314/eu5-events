## flavor_sco.1 苏格兰贵族征税风波

**时间范围**：1440.1.1 - 1460.1.1 （每月 10% 概率触发）

**触发条件**：
- 国家必须存在一位统治者。
- 国内必须存在至少一位成年、拥有贵族阶层身份、且其家族与当前统治者家族不同的角色。

**关键效果**：
- **选项 A (历史选项)**：
  - 国库获得相当于当前贵族阶层基础税收6倍的金币。
  - 贵族阶层满意度小幅下降。
  - 贵族阶层财富减少相当于其基础税收6倍的金币。
  - 政府权力获得极大提升。
- **选项 B**：
  - 国家威望小幅下降。
  - 贵族阶层满意度小幅提升。
  - 国家稳定度小幅提升。

**背景介绍**：
在15世纪中叶的苏格兰，王室与拥有强大地方势力的贵族家族之间关系微妙。为了充实国库或巩固王权，统治者有时会考虑向那些与自己并非同宗的强大贵族征税。这一举措虽然能迅速带来财富，但也必然会引起贵族阶层的不满，考验着统治者的政治手腕与统治根基。

**完整事件代码**：
```pdx
flavor_sco.1 = {
	type = country_event
	title = flavor_sco.1.title
	desc = flavor_sco.1.desc
	historical_info = flavor_sco.1.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SCO
		from = 1440.1.1
		to = 1460.1.1
		monthly_chance = 10
	}

	trigger = {
		exists = ruler
		any_character = {
			has_estate = estate_type:nobles_estate
			has_dynasty = yes
			dynasty != root.ruler.dynasty
			is_adult = yes
		}
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_character = {
			limit = {
				has_estate = estate_type:nobles_estate
				dynasty != root.ruler.dynasty
				is_adult = yes
			}
			save_scope_as = target_character
		}
		ruler = { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_sco.1.a
		historical_option = yes
		add_gold = {
			value = root.estate_tax_base:nobles_estate
			multiply = 6
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_gold_to_estate = {
			estate_type = estate_type:nobles_estate
			value = {
			value = root.estate_tax_base:nobles_estate
				multiply = -6
			}
		}

		add_government_power = government_power_extreme_bonus

	}
	
	option = {
		name = flavor_sco.1.b
		add_prestige = prestige_mild_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_stability = stability_mild_bonus
	}
}
```