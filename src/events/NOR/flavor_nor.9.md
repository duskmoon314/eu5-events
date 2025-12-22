## [flavor_nor.9] 挪威对赫布里底群岛的征税冲突

**时间范围**  
无明确时间范围（事件代码中未定义 `from` 和 `to` 字段）

**触发条件**  
无明确触发条件（事件代码中未定义 `trigger` 字段）

**关键效果**  
- **选项 A**（`flavor_nor.9.a`）：
  - **领土核心**：在赫布里底群岛地区（`hebrides_area`）内，所有当前不属于挪威（`c:NOR`）核心的省份，将添加挪威的核心。
  - **外交关系**：苏格兰（`c:SCO`）对挪威获得一个名为 `nor_taxation_conflict_over_hebrides` 的意见修正。

**背景介绍**  
该事件反映了历史上挪威王国与苏格兰王国在赫布里底群岛地区的领土与税收争端。挪威长期宣称对该群岛拥有主权，并试图在当地行使征税权，这引发了与苏格兰的持续外交摩擦与冲突。事件描绘了挪威贵族阶层（通过事件插图体现）在此争端中的强硬立场，以及试图通过强化核心宣称来巩固对群岛控制权的行动。

**完整事件代码**
```pdx
flavor_nor.9 = {
	type = country_event
	title = flavor_nor.9.title
	desc = flavor_nor.9.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
		
	option = {
		name = flavor_nor.9.a
		area:hebrides_area = {
			every_location_in_area = {
				limit = {
					NOT = { is_core_of = c:NOR }
				}
				add_core = c:NOR
			}

		}

		c:SCO = {
			add_opinion = { target = root modifier = nor_taxation_conflict_over_hebrides }
		}
	}
}
```