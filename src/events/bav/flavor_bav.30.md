## [flavor_bav.30] 巴伐利亚选帝侯事件

### 时间范围
- 事件无明确 `from` 和 `to` 日期限制，为动态触发事件。
- 触发概率：代码中未指定 `monthly_chance`，具体触发条件取决于游戏逻辑。

### 触发条件
- 事件代码中未包含 `trigger` 字段，触发条件由游戏引擎根据上下文动态决定。

### 关键效果
- **选项 A** (`flavor_bav.30.a`)：
  - 神圣罗马帝国 (`international_organization:hre`) 移除当前处于战争状态的选帝侯 (`scope:elector_at_war`) 的选帝侯特殊地位 (`special_status:elector`)。
  - 触发事件 `flavor_bav.32` 给处于战争状态的选帝侯。
  - 神圣罗马帝国授予巴伐利亚 (`scope:bavaria_country`) 选帝侯特殊地位。
  - 巴伐利亚获得巨额威望 (`add_prestige = prestige_extreme_bonus`)。

### 背景介绍
该事件模拟了神圣罗马帝国内部选帝侯地位的动态变化。当一位现任选帝侯陷入战争时，帝国可能剥夺其选帝侯资格，并将其授予其他有影响力的诸侯，例如巴伐利亚。这反映了中世纪晚期至近代早期神圣罗马帝国政治中，选帝侯地位与军事、外交局势紧密相关的特点。巴伐利亚作为帝国的重要诸侯，长期觊觎并多次实际获得选帝侯地位，以提升其在帝国议会中的政治影响力。

### 完整事件代码
```pdx
flavor_bav.30 = {
    type = country_event
    title = flavor_bav.30.title
    desc = flavor_bav.30.desc

    illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_bav.30.a

		international_organization:hre = {
			international_organization_remove_special_status = {
				type = special_status:elector
				country = scope:elector_at_war
			}
		}
		scope:elector_at_war = { trigger_event_non_silently = flavor_bav.32 }
		international_organization:hre = {
			international_organization_add_special_status = {
				type = special_status:elector
				country = scope:bavaria_country
			}
		}
		add_prestige = prestige_extreme_bonus
	}
}
```