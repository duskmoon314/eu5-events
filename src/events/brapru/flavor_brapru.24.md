## flavor_brapru.24 天鹅骑士团

### 时间范围
**1420.1.1 - 1460.1.1**（每月 5% 概率触发）

### 触发条件
- 国家宗教为 **天主教**。
- 国家拥有 **统治者**。
- 该统治者拥有 **王朝**。

### 关键效果
**选项 A：`flavor_brapru.24.a` (历史选项)**
- 解锁法律：**骑士团法**。
- 解锁并立即启用政策：**天鹅骑士团政策**。
- 当前统治者加入 **天鹅骑士团**。
- 花费 **12 倍** 的金钱。
- 获得 **少量威望**。
- 向所有已知的、信奉天主教且统治者与本国统治者同王朝的国家，非静默地触发事件 **`flavor_brapru.25`**。

**选项 B：`flavor_brapru.24.b`**
- 获得 **少量稳定度**。

### 背景介绍
此事件模拟了勃兰登堡-普鲁士地区在15世纪上半叶，一位信奉天主教的统治者建立或加入“天鹅骑士团”的历史可能性。天鹅骑士团是当时存在于神圣罗马帝国内的一种宗教军事骑士团，通常由贵族组成，旨在维护信仰和封建秩序。选择建立骑士团（历史选项）需要投入大量资源，但能提升国家威望、解锁新的法律与政策，并可能影响同王朝的其他天主教国家。另一个选项则更为保守，选择将资源用于巩固国内稳定。

### 完整事件代码
```txt
flavor_brapru.24 = { #Order of The Swan
	type = country_event
	title = flavor_brapru.24.title
	desc = flavor_brapru.24.desc
	historical_info = flavor_brapru.24.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1420.1.1 #1440 in our timeline
		to = 1460.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = armed
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
		ruler = { save_scope_as = country_ruler }
	}

	trigger = {
		religion = religion:catholic
		has_ruler = yes
		ruler = {
			has_dynasty = yes
		}
	}

	option = {
		name = flavor_brapru.24.a
		historical_option = yes
		unlock_law_effect = { type = order_of_chivalry_law }
		unlock_policy_effect = { type = order_of_the_swan_policy }
		add_policy = policy:order_of_the_swan_policy
		scope:country_ruler = { join_specific_order_of_chivalry = { type = order_of_the_swan } }

		change_gold_effect = { scale = -12 }

		add_prestige = prestige_mild_bonus

		every_known_country = {
			limit = {
				religion = religion:catholic
				has_ruler = yes
				ruler = {
					has_dynasty = yes
					dynasty = ROOT.ruler.dynasty
				}
			}
			trigger_event_non_silently = flavor_brapru.25
		}
	}

	option = {
		name = flavor_brapru.24.b

		add_stability = stability_mild_bonus
	}
}
```