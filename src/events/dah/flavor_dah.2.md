## flavor_dah.2 达荷美建国 - 向所有人宣告

**时间范围**  
无明确时间范围（代码中未定义 `from` 和 `to` 字段）

**触发条件**  
代码中未定义 `trigger` 字段，该事件可能由脚本或其它事件直接调用。

**关键效果**  
- **选项：** `flavor_dah.2.a`（代码中未标注为历史选项）
  - 将省份定义 `fon_province` 中所有可拥有的地块的所有权转移给国家 `DAH`（达荷美）。
  - 为国家 `DAH` 在上述所有地块上添加核心。

**背景介绍**  
该事件模拟了达荷美王国（Dahomey）的建立过程。达荷美是西非历史上一个重要的王国，以其军事组织、母系社会结构和在跨大西洋奴隶贸易中的角色而闻名。此事件可能代表了达荷美国家在特定核心领土上的正式确立，并向游戏世界宣告其存在。

**完整事件代码**
```txt
flavor_dah.2 = { #Founding of Dahomey - Message for Everyone
	type = country_event
	title = flavor_dah.2.title
	desc = flavor_dah.2.desc

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}
	
	option = {
		name = flavor_dah.2.a

		show_as_tooltip = {
			province_definition:fon_province = {
				every_location_in_province_definition = {
                    limit = { is_ownable = yes }
					change_location_owner = c:DAH
					add_core = c:DAH
				}
			}
		}
	}
}
```