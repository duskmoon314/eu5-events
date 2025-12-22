## flavor_tur.172 削减成本

**时间范围**：1737.1.1 - 1837.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组。
- 国家已启用奴隶制。
- 首都市场正在交易“奴隶”商品。
- 国家**不**拥有以下任一文化：
  - 切尔克斯文化
  - 格鲁吉亚文化
  - 阿布哈兹文化
- 满足以下任一条件：
  - 拥有政府改革“奥斯曼帝国后宫”
  - 拥有政策“后宫政策”
  - 拥有政策“瓦利德苏丹宫廷政策”

**关键效果**：
- **选项 A (历史选项)**：
  - 社会价值观“神秘主义 vs 法学”向“神秘主义”方向轻微移动。
  - 首都市场的“奴隶”商品供应量获得“温和增益”。
  - 贵族阶层满意度获得“显著增益”。
- **选项 B**：
  - 社会价值观“神秘主义 vs 法学”向“法学”方向移动。
  - 社会价值观“农奴制 vs 自由民”向“农奴制”方向轻微移动。
  - 贵族阶层满意度受到“显著惩罚”。

**背景介绍**：
在奥斯曼帝国时期，后宫（Harem）不仅是苏丹的家庭居所，也是一个重要的政治和行政中心。后宫的管理、人员（包括太监和女眷）的供养以及相关的宫廷仪式需要巨大的开支。为了维持这一庞大体系的运转，帝国有时会寻求削减成本或增加收入的方法，特别是在涉及奴隶贸易和宫廷贵族利益的事务上。此事件反映了帝国在财政压力与维持传统权力结构之间所做的权衡。

**完整事件代码**：
```pdx
flavor_tur.172 = { #Cutting Corners
	type = country_event
	title = flavor_tur.172.title
	desc = flavor_tur.172.desc

	historical_info = flavor_tur.172.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1737.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		religion.group = religion_group:muslim

		has_slavery = yes

		capital.market = { is_traded_in_market = goods:slaves_goods }

		NOR = {
			culture = culture:circassian_culture
			culture = culture:georgian_culture
			culture = culture:abkhazian_culture
		}

 		OR = {
 			has_reform = government_reform:ottoman_imperial_harem
 			has_policy = harem_policy
 			has_policy = valide_sultan_court_policy
 		}
	}

	immediate = {

		capital = { save_scope_as = target_location }
	}

	option = {
		name = flavor_tur.172.a
		historical_option = yes

		change_societal_value = { type =mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }

		capital.market = {
			add_goods_supply = {
				goods = goods:slaves_goods
				amount = market_goods_mild_gain
			}
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
	}

	option = {
		name = flavor_tur.172.b

		change_societal_value = { type =mysticism_vs_jurisprudence value = societal_value_move_to_right }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
	}
}
```