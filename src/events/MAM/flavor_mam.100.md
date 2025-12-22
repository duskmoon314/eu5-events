## flavor_mam.100 曼萨·穆萨的朝觐

### 时间范围
**1300.1.1 - 1340.1.1**，每月 **80%** 概率触发。

### 触发条件
- 国家拥有开罗（Cairo）地区。

### 关键效果
- **历史选项**：选择“至少最坏的情况已经过去”（`flavor_mam.100.a`）将产生以下效果：
  1. **首都市场**：
     - 添加一个持续 **24** 个月的临时需求 `mam_mansa_musas_visit`，其规模随人口增长（缩放系数 0.003）。
     - 为市场增加大量黄金（`goods_gold`）供应，数量为 `market_goods_ultimate_bonus`。
     - 为市场增加大量宝石（`gems`）供应，数量为 `market_goods_severe_gain`。
     - 为市场增加适量盐（`salt`）供应，数量为 `market_goods_mild_gain`。
  2. **国家**：
     - 增加巨额通货膨胀，数值为 `inflation_extreme_penalty`。

### 背景介绍
该事件模拟了马里帝国曼萨·穆萨（Mansa Musa）于14世纪初前往麦加朝觐的历史事件。作为当时世界上最富有的人之一，曼萨·穆萨在途经开罗时，其庞大的随行队伍和慷慨的黄金馈赠对当地经济造成了巨大冲击，一方面带来了黄金、宝石和盐等商品的涌入，另一方面也因黄金大量流入市场而引发了严重的通货膨胀。

### 完整事件代码
```plaintext
flavor_mam.100 = {
	type = country_event
	title = flavor_mam.100.title
	desc = flavor_mam.100.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAM
		from = 1300.1.1
		to = 1340.1.1
		monthly_chance = 80
	}

	trigger = {
		owns = location:cairo
	}

	immediate = {
		character:mal_musa_keita = {
			save_scope_as = mansa_musa
		}
	}

	#At least the worst is over
	option = {
		name = flavor_mam.100.a
		historical_option = yes
		capital.market = {
			add_temporary_demand = {
				type = demand:mam_mansa_musas_visit
				months = 24
				scale_with_pop = 0.003
			}
			add_goods_supply = {
				goods = goods:goods_gold
				amount = market_goods_ultimate_bonus
			}
			add_goods_supply = {
				goods = goods:gems
				amount = market_goods_severe_gain
			}
			add_goods_supply = {
				goods = goods:salt
				amount = market_goods_mild_gain
			}
		}
		add_inflation = inflation_extreme_penalty
	}
}
```