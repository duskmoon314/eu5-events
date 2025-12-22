## flavor_oma.7 阿曼乳香贸易发展

**时间范围**：1500.1.1 - 1700.1.1，每月 5% 概率触发

**触发条件**：
- 国家拥有米尔巴特（mirbat）地区。
- 米尔巴特地区的原材料为乳香（incense）。
- 米尔巴特地区的原材料工人数量大于等于2。
- 国家持有的黄金数量大于等于其月度贸易与税收收入的两倍。

**关键效果**：
- **选项 A (flavor_oma.7.a)**：
  - 米尔巴特地区的最大原材料工人数量增加2。
  - 为米尔巴特地区添加一个持续15年的修正“increased_incense_production”（增加乳香产量），效果模式为叠加并延长。
  - 消耗等同于国家当前全部黄金的金额。
- **选项 B (flavor_oma.7.b)**：
  - 无具体效果。

**背景介绍**：
在16至17世纪，阿曼苏丹国控制着阿拉伯半岛东南部的重要港口和贸易路线。米尔巴特地区以出产高品质的乳香而闻名，乳香是当时国际贸易中极具价值的商品。此事件模拟了阿曼统治者面临的一个抉择：是否投入大量资金，扩大米尔巴特乳香产区的生产规模，以巩固其在印度洋香料贸易中的优势地位。

**完整事件代码**：
```pdx
flavor_oma.7 = {
	type = country_event
	title = flavor_oma.7.title
	desc = flavor_oma.7.desc

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_incense.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = OMA
		from = 1500.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:mirbat
		location:mirbat = {
			raw_material = goods:incense
			rgo_workers >= 2
		}
		gold >= {
			value = root.monthly_income_trade_and_tax
			multiply = 2
		}
	}

	immediate = {
		location:mirbat = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_oma.7.a

		location:mirbat = {
			change_max_raw_material_workers = 2
			add_location_modifier = {
				modifier = increased_incense_production
				years = 15
				mode = add_and_extend
			}
		}

		change_gold_effect = { scale = -1 }
	}

	option = {
		name = flavor_oma.7.b

	}
}
```