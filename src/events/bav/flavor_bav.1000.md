## flavor_bav.1000 维特尔斯巴赫家族与科隆

**时间范围**：1337.1.1 - 1837.1.1 (每月 20% 概率)

**触发条件**：
*   科隆选侯国 (KOL) 存在。
*   玩家国家 (巴伐利亚，BAV) 与科隆未处于战争状态。
*   科隆的统治者与巴伐利亚的统治者属于同一王朝，但并非同一人物。
*   科隆在神圣罗马帝国 (HRE) 中拥有选帝侯身份。

**关键效果**：
*   **选项 A (当科隆不是宿敌时)**：
    *   支付相当于科隆5个月贸易与税收收入的金钱。
    *   触发科隆的后续事件 `flavor_bav.1001`。
    *   科隆对巴伐利亚获得“支持我方王朝成员”好感度修正。
*   **选项 B (当科隆是宿敌时)**：
    *   移除科隆作为宿敌。
    *   支付相当于科隆5个月贸易与税收收入的金钱。
    *   触发科隆的后续事件 `flavor_bav.1001`。
    *   科隆对巴伐利亚获得“支持我方王朝成员”好感度修正。
*   **选项 C**：
    *   无效果。

**背景介绍**：
在中世纪晚期的神圣罗马帝国，王朝政治是权力博弈的核心。当巴伐利亚的维特尔斯巴赫家族发现其旁系成员统治着同为选帝侯的科隆时，便面临一个战略抉择。是花费资源巩固家族纽带，增强在帝国议会中的影响力，还是选择袖手旁观？这一事件反映了帝国内部通过家族网络巩固权力、争取选帝侯支持的常见政治操作。

**完整事件代码**：
```pdx
flavor_bav.1000 = {
	type = country_event

	title = flavor_bav.1000.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					c:KOL = { is_rival_of = root }
				}
				desc = flavor_bav.1000.desc_rival
			}
			triggered_desc = {
				desc = flavor_bav.1000.desc
			}
		}
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BAV
		from = 1337.1.1
		to = 1837.1.1
		monthly_chance = 20
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		#Cologne exists, we are not at war, is an elector and is of our dynasty
		international_organization:hre = {
			country_has_special_status = {
				type = special_status:elector
				country = c:KOL
			}
		}
		c:KOL ?= {
			NOT = { is_at_war_with = root }
			ruler ?= {
				this != root.ruler
				dynasty = root.ruler.dynasty
			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:KOL.ruler = {
			save_scope_as = kol_ruler
		}
	}


	option = {
		name = flavor_bav.1000.a
		trigger = {
			NOT = {c:KOL = { is_rival_of = root }}
		}
		add_gold = { value = c:KOL.monthly_income_trade_and_tax multiply = -5.00 }
		c:KOL = {
			trigger_event_non_silently = flavor_bav.1001
			add_opinion = { target = root modifier = opinion_bolster_up_our_dynasty_member }
		}
	}
	option = {
		name = flavor_bav.1000.b
		trigger = {
			c:KOL = { is_rival_of = root }
		}
		remove_rival = c:KOL
		add_gold = { value = c:KOL.monthly_income_trade_and_tax multiply = -5.00 }
		c:KOL = {
			trigger_event_non_silently = flavor_bav.1001
			add_opinion = { target = root modifier = opinion_bolster_up_our_dynasty_member }
		}
	}
	option = {
		name = flavor_bav.1000.c
	}
}
```