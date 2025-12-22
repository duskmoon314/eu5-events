## [flavor_tur.1006] 斯坎德培的挑战

**时间范围**  
无特定时间范围（`from` 和 `to` 未定义），事件在满足触发条件后可能发生。

**触发条件**  
- 国家至少有一个敌对国（`any_rival` 数量大于 0）。
- 角色 `skanderbeg_kastrioti`（斯坎德培）存活（`is_alive = yes`）且其拥有者（`owner`）为当前国家（`root`）。

**关键效果**  
- **选项 A**（`flavor_tur.1006.a`）：  
  将 `skanderbeg_kastrioti` 角色移动到目标国家（`scope:target_country`）。该操作在提示信息中显示（`show_as_tooltip`），但未标注为历史选项（`historical_option` 未定义）。

**背景介绍**  
斯坎德培（乔治·卡斯特里奥蒂）是15世纪阿尔巴尼亚的民族英雄，曾领导抵抗奥斯曼帝国的入侵。在奥斯曼帝国（游戏中的土耳其）视角下，斯坎德培作为一位杰出的军事领袖，其动向可能对地区势力平衡产生影响。本事件模拟了当斯坎德培效忠于奥斯曼帝国时，面对外部敌对势力可能引发的内部决策情景。

**完整事件代码**  
```plaintext
flavor_tur.1006 = {
	type = country_event
	title = flavor_tur.1006.title
	desc = flavor_tur.1006.desc

	trigger = {
		any_rival = {
			count > 0
		}
		character:skanderbeg_kastrioti ?= {
			is_alive = yes
			owner ?= root
		}
	}

	immediate = {
		character:skanderbeg_kastrioti = {
			save_scope_as = target_character
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_tur.1006.a

		show_as_tooltip = {
			scope:target_character = {
				move_country = scope:target_country
			}
		}
	}
}
```