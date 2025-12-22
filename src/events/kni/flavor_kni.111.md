## flavor_kni.111 骑士团请愿

**时间范围**：无明确起止日期（`from`/`to` 未定义），事件仅触发一次 (`fire_only_once = yes`)

**触发条件**：此事件为特定国家事件，由游戏内部机制触发，代码中未定义 `trigger` 字段。

**关键效果**：
- **选项 A**：
  - 如果国家宗教所属的国际组织“天主教会”已有活跃决议：
    - 国家损失相当于20倍月度收入的金币。
    - 国家 `KNI` 获得针对安条克 (`antioch`) 省份所有者的“征服省份”宣战理由。
    - 国家 `KNI` 获得相当于玩家20倍月度收入的金币。
    - 国家 `KNI` 宗教影响力增加20。
  - 否则：
    - 向国际组织“天主教会”提议“发起十字军”决议，并投赞成票。
    - 国家损失相当于20倍月度收入的金币。
    - 国家 `KNI` 获得相当于20倍月度收入的金币。
    - 国家 `KNI` 宗教影响力增加20。
  - 国家获得大量政府力量加成 (`government_power_extreme_bonus`)。

- **选项 B**：
  - 国家与国家 `KNI` 的关系因“拒绝十字军请愿”而恶化。
  - 国家 `KNI` 将触发事件 `flavor_kni.112`。
  - 国家获得大量政府力量惩罚 (`government_power_extreme_penalty`)。

**背景介绍**：
此事件模拟了中世纪耶路撒冷圣约翰医院骑士团（即马耳他骑士团，游戏内代码KNI）向天主教君主请求发起十字军东征的历史情境。骑士团作为活跃于东地中海的前线军事修会，经常呼吁欧洲天主教国家发动新的十字军，以收复圣地或对抗穆斯林势力。君主的回应不仅影响与骑士团的关系，也关乎其在天主教世界中的声望和宗教义务。

**完整事件代码**：
```pdx
flavor_kni.111 = {
	type = country_event
	title = flavor_kni.111.title
	desc = flavor_kni.111.desc
	fire_only_once = yes

	illustration_tags = {
        10 = armed
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kni.111.a

		if = {
			limit = {
				religion = {
					international_organization:catholic_church = {
						has_active_resolution = yes
					}
				}
			}
			change_gold_effect = { scale = -20 }
			c:KNI = {
				add_casus_belli = {
					target = location:antioch.owner
					type = casus_belli:cb_conquer_province
					province = location:antioch.province
				}
				add_gold = {
					value = root.monthly_income_trade_and_tax
					multiply = 20
				}
				add_religious_influence_if_valid = {
					VALUE = 20
				}
			}
		}
		else = {
			propose_resolution = {
				resolution = resolution:call_crusade
				actor = root
				recipient = international_organization:catholic_church
				target = scope:target_country
				vote = yes
			}
			change_gold_effect = { scale = -20 }
			c:KNI = {
				change_gold_effect = { scale = 20 }
				add_religious_influence_if_valid = {
					VALUE = 20
				}
			}
		}
		add_government_power = government_power_extreme_bonus
	}

	option = {
		name = flavor_kni.111.b

		custom_tooltip = opinion_deteriorates_and_gets_event_tt
		hidden_effect = {
			reverse_add_opinion = {
				target = c:KNI
				modifier = denied_petition_for_crusade_modifier
			}
			c:KNI = {
				trigger_event_non_silently = flavor_kni.112
			}
		}
		add_opinion = {
			target = c:KNI
			modifier = denied_petition_for_crusade_modifier
		}
		add_government_power = government_power_extreme_penalty
	}
}
```