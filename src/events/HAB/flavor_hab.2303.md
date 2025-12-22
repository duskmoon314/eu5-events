## [flavor_hab.2303] 负面回应

**时间范围**  
该事件为动态历史事件，无固定的 `from` 和 `to` 日期限制，其触发依赖于游戏进程中的特定条件。事件触发概率由游戏引擎根据相关条件动态计算，代码中未指定 `monthly_chance`。

**触发条件**  
事件代码中未直接包含 `trigger` 字段。通常，此类事件的触发条件定义在游戏的其他逻辑或前置事件中，本代码片段仅展示了事件被触发后的内容。

**关键效果**  
事件提供一个选项，选择后会产生以下效果：
*   **选项名称**: `flavor_hab.2303.a`
*   **效果**: 此选项将触发一个显示为提示框的互相同意修正效果。
    *   与目标国家 `c:BUR`（勃艮第）互相添加名为 `hab_austro_burgundian_friendship_refused` 的意见修正。

**背景介绍**  
此事件模拟了哈布斯堡王朝（奥地利）与勃艮第公国之间一次关键的外交互动。从事件名称“负面回应”及效果来看，它可能代表了奥地利方面拒绝了勃艮第提出的某项重要提议或联盟请求，例如关于领土继承、军事同盟或王室联姻的谈判破裂。这种拒绝导致两国关系恶化，在彼此间留下了负面的外交印象。

**完整事件代码**
```pdx
flavor_hab.2303 = { #Negative Response
    type = country_event
	title = flavor_hab.2303.title
	desc = flavor_hab.2303.desc

    option = {
        name = flavor_hab.2303.a
		show_as_tooltip = {
			add_opinion_mutual_effect = {
				target = c:BUR
				modifier = hab_austro_burgundian_friendship_refused
			}
		}
    }
}
```