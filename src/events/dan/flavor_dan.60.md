## flavor_dan.60 珍宝舰队沉没

**时间范围**  
事件可触发时间范围：无明确 `from` 和 `to` 日期限制，但为一次性事件（`fire_only_once = yes`）。  
触发概率：无 `monthly_chance` 字段，由触发条件满足时立即触发。

**触发条件**  
- 国家首都 **不** 位于省份定义 `gotland_province`（即哥特兰省）。

**关键效果**  
- **选项**：`flavor_dan.60.a`  
  - 效果：  
    - 添加海军传统修正：`navy_tradition_weak_penalty`（海军传统弱惩罚）  
    - 改变黄金效果：黄金减少，规模为 `-2`

**背景介绍**  
该事件模拟了历史上丹麦珍宝舰队遭遇海难沉没的事件。当丹麦（或相关国家）的首都不在哥特兰省时，可能触发此事件，象征着一次重大的海军损失与财政打击，对国家海军传统与国库造成负面影响。

**完整事件代码**  
```pdx
flavor_dan.60 = { #Sinking of the Treasure Fleet
	type = country_event
	title = flavor_dan.60.title
	desc = flavor_dan.60.desc

	fire_only_once = yes

	historical_info = flavor_dan.60.historical_info

	trigger = {
		NOT = {
			capital = { province_definition = province_definition:gotland_province }
		}
	}

	option = {
		name = flavor_dan.60.a
		add_navy_tradition = navy_tradition_weak_penalty
		change_gold_effect = { scale = -2 }
	}
}
```