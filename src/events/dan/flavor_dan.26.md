## flavor_dan.26 编年史《日德兰编年史》

**时间范围**：1342.1.1 - 1836.1.1（每月 2% 概率）

**触发条件**：
- 完全控制地区 `denmark_area`（即整个丹麦地区）。

**关键效果**：
- **选项 A (flavor_dan.26.a)**：
  - 在首都创建一件艺术品：
    - 类型：编年史
    - 品质：75
    - 标识：`chronica_jutensis`
- **选项 B (flavor_dan.26.b)**：
  - 减少相当于 4 个月收入的金币。
  - 为当前主流文化添加 `cultural_tradition_mild_bonus`（文化传统轻度增益）。
  - 在首都创建一件艺术品：
    - 类型：编年史
    - 品质：75
    - 标识：`chronica_jutensis`

**背景介绍**：
《日德兰编年史》是一部中世纪拉丁语编年史，主要记载了丹麦的历史，特别是日德兰地区的事件。它被认为是研究丹麦早期历史的重要文献之一。该事件模拟了在丹麦统一并稳固控制其核心地区后，资助或推动此类重要历史文献编纂的文化活动，这既能提升国家的文化声望，也可能需要一定的财政投入。

**完整事件代码**：
```pdx
flavor_dan.26 = { #Chronica Jutensis
	type = country_event
	title = flavor_dan.26.title
	desc = flavor_dan.26.desc
	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_books.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1342.1.1
		to = 1836.1.1
		monthly_chance = 2
	}

	historical_info = flavor_dan.26.historical_info

	trigger = {
		own_entire_area = area:denmark_area
	}

	immediate = {
		capital = {
			create_art = {
				quality = 75
				location = root.capital
				type = work_of_art_type:chronicle
				key = chronica_jutensis
			}
		}
	}

	option = {
		name = flavor_dan.26.a
		show_as_tooltip = {
			capital = {
				create_art = {
					quality = 75
					location = root.capital
					type = work_of_art_type:chronicle
					key = chronica_jutensis
				}
			}
		}
	}

	option = {
		name = flavor_dan.26.b
		change_gold_effect = { scale = -4 }
		culture = {
			add_cultural_tradition = cultural_tradition_mild_bonus
		}
		show_as_tooltip = {
			capital = {
				create_art = {
					quality = 75
					location = root.capital
					type = work_of_art_type:chronicle
					key = chronica_jutensis
				}
			}
		}
	}
}
```