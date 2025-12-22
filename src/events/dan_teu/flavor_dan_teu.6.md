## flavor_dan_teu.6 条顿骑士团与爱沙尼亚独立战争

### 时间范围
- **事件窗口**：无明确 `from` 与 `to` 日期限制，为动态触发事件。
- **触发概率**：无 `monthly_chance` 字段，由游戏逻辑动态判定。

### 触发条件
事件代码中未直接包含 `trigger` 字段。此事件通常由游戏内部逻辑（如特定战争、外交状态或脚本调用）触发，具体条件需参考其他关联脚本或事件链。

### 关键效果
- **选项 A** (`flavor_dan_teu.6.a`)：
  - 作为防御方加入战争：`join_war_as_defender = { war = scope:TEU_independence_war_estonian }`
  - 此选项无 `historical_option` 标记。

### 背景介绍
此事件涉及条顿骑士团（Teutonic Order）与爱沙尼亚独立战争（Estonian War of Independence）的互动。在游戏中，当爱沙尼亚地区爆发针对条顿骑士团统治的独立战争时，此事件可能被触发，为玩家或AI控制的条顿骑士团提供介入战争的机会。事件反映了中世纪波罗的海地区复杂的政治与军事冲突，条顿骑士团作为该区域的重要军事力量，常卷入当地民族与宗教势力的斗争中。

### 完整事件代码
```plaintext
flavor_dan_teu.6 = {
	type = country_event
	title = flavor_dan_teu.6.title
	desc = flavor_dan_teu.6.desc
	historical_info = flavor_dan_teu.1.historical_info
	
	illustration_tags = {
        10 = armed
        10 = exterior
    }

	immediate = {
		if = {
			limit = {
				is_ai = no
			}
			scope:teu_affected_pop = {
				save_scope_as = target_pop_bckg
			}
			scope:TEU_independence_war_estonian = {
				event_illustration_estate_foreground_effect = { foreground = estate_type:peasants_estate }
			}
		}
	}

	option = {
		name = flavor_dan_teu.6.a

		join_war_as_defender = { war = scope:TEU_independence_war_estonian }
	}
}
```