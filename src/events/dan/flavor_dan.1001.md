## flavor_dan.1001 丹麦提议购买贸易办事处权利

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件由特定条件触发，无固定月度概率。

**触发条件**  
事件代码中未直接定义 `trigger` 字段，因此无明确触发条件。事件可能由游戏内其他机制（如特定外交互动、时间节点或前置事件）触发。

**关键效果**  
- **选项 A（历史选项）**：
  - 丹麦（DAN）对事件发起国（`root`）获得“opinion_dansborg”好感度修正。
  - 事件发起国获得相当于丹麦 **4 倍月度贸易与税收收入** 的金钱。
  - 触发丹麦的后续事件 `flavor_dan.1002`（静默触发）。
  - 在丹斯堡（`dansborg`，即卡拉卡尔地区）为丹麦建造 **1 级贸易办事处**。
- **选项 B**：
  - 触发丹麦的后续事件 `flavor_dan.1003`（非静默触发）。

**背景介绍**  
该事件模拟了丹麦试图在印度东南部的卡拉卡尔（丹斯堡）地区购买贸易办事处权利的历史情境。17世纪至18世纪，欧洲殖民国家（如丹麦、英国、法国）在印度沿海争夺贸易据点，以控制香料、纺织品等商品的贸易。丹麦东印度公司曾在该区域建立贸易站，此事件可能反映了丹麦通过外交或经济手段，试图从当地统治者或其他欧洲势力手中获取贸易特权，以巩固其在南亚的商业地位。

**完整事件代码**
```plaintext
flavor_dan.1001 = { #Denmark offers to buy Trade Office Rigts
	hide_portraits = yes
	type = country_event
	title = flavor_dan.1001.title
	desc = flavor_dan.1001.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		location:karaikal = {
			save_scope_as = dansborg
		}
		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_dan.1001.a
		historical_option = yes

		c:DAN = {
			add_opinion = {
				target = root
				modifier = opinion_dansborg
			}
		}

		add_gold = { value = c:DAN.monthly_income_trade_and_tax multiply = 4 }
		c:DAN = {
			trigger_event_silently = { id = flavor_dan.1002 }
		}
		scope:dansborg = {
			change_building_level_in_location = {
				building = building_type:trade_office
				value = 1
				owner = c:DAN
			}
		}
	}
	option = {
		name = flavor_dan.1001.b
		c:DAN = {
			trigger_event_non_silently = { id = flavor_dan.1003 }
		}
	}
}
```