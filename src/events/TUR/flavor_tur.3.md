## flavor_tur.3 奥斯曼与波斯关系处理

### 时间范围
- **事件周期**：无明确 `from` 和 `to` 日期限制，为动态历史事件
- **触发概率**：无 `monthly_chance` 字段，触发依赖条件满足

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **核心触发**：事件本身无全局 `trigger` 字段，其触发由游戏引擎在满足特定历史条件时调用。事件选项的可用性取决于波斯（`scope:persia`）是否拥有特定变量。

### 关键效果
事件提供两个处理与波斯关系的选项，其可用性和效果如下：

1.  **选项 A**
    *   **名称**：`flavor_tur.3.a`
    *   **可用条件**：波斯（`scope:persia`）拥有变量 `full_reconciliation`。
    *   **效果**：
        *   波斯对本国（`root`，即奥斯曼）增加名为 `full_reconciliation` 的外交观点修正。
        *   波斯移除变量 `full_reconciliation`。

2.  **选项 B**
    *   **名称**：`flavor_tur.3.b`
    *   **可用条件**：波斯（`scope:persia`）拥有变量 `moderate_treaty`。
    *   **效果**：
        *   波斯对本国（`root`，即奥斯曼）增加名为 `moderate_treaty` 的外交观点修正。
        *   （隐藏效果）波斯移除变量 `moderate_treaty`。

### 背景介绍
此事件模拟了奥斯曼帝国与萨法维波斯帝国之间复杂多变的外交关系。两个帝国作为伊斯兰世界的主要逊尼派与什叶派政权，在领土、宗教影响力和地区霸权上存在长期竞争。事件中的两个选项可能对应历史上不同时期双方达成的重大条约或和解协议，例如《阿马西亚和约》（1555年）或后续的边界划分协定，旨在通过外交手段暂时缓和紧张局势或确立某种程度的共处框架。

### 完整事件代码
```plaintext
flavor_tur.3 = {
	type = country_event
	title = flavor_tur.3.title
	desc = flavor_tur.3.desc

	historical_info = flavor_tur.3.historical_info


	option = {
		name = flavor_tur.3.a
		trigger = {
			scope:persia = {
				has_variable = full_reconciliation
			}
		}
		scope:persia = {
			add_opinion = { target = root modifier = full_reconciliation }
			remove_variable = full_reconciliation
		}
	}
	option = {
		name = flavor_tur.3.b
		trigger = {
			scope:persia = {
				has_variable = moderate_treaty
			}
		}
		scope:persia = {
			add_opinion = { target = root modifier = moderate_treaty }
			hidden_effect = {
				remove_variable = moderate_treaty
			}
		}
	}
}
```