## flavor_boh.40 库特纳霍拉矿场扩建

### 时间范围
**1350.1.1 - 1450.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家必须拥有库特纳霍拉（`location:kutna_hora`）地区。

### 关键效果
**选项 A：`flavor_boh.40.a`**
- **花费**：国库黄金减少（`change_gold_effect = { scale = -6 }`）。
- **库特纳霍拉地区效果**：
  - 发展度获得温和提升（`change_development = development_mild_bonus`）。
  - 繁荣度获得显著提升（`change_prosperity = prosperity_severe_bonus`）。
  - **条件分支**：
    - 如果该地区原材料产区（RGO）尚未完全扩建（`is_full_expanded_rgo = no`）：则增加 **3** 个最大原材料工人岗位（`change_max_raw_material_workers = 3`）。
    - 否则：为该地区添加一个持续 **10** 年的“矿场扩建”修正（`expanded_mines_modifier`），效果为叠加并延长（`mode = add_and_extend`）。
- **设置变量**：设置变量 `prevent_kutna_hora_flood`。
- **提示**：附带自定义提示文本 `flavor_boh.40.a.tt`。

**选项 B：`flavor_boh.40.b`**
- **效果**：国家威望受到温和惩罚（`add_prestige = prestige_mild_penalty`）。

### 背景介绍
库特纳霍拉是波希米亚王国（BOH）境内重要的银矿中心，在中世纪晚期是欧洲主要的白银来源地之一。该事件模拟了王国在1350年至1450年间，决定是否投入资源进一步扩建和开发这一关键矿区的历史抉择。扩建矿场能显著提升当地的经济产出与繁荣，但也需要巨额的资金投入。

### 完整事件代码
```pdx
flavor_boh.40 = { # Expanding Kutná Hora
	type = country_event
	title = flavor_boh.40.title
	desc = flavor_boh.40.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BOH
		from = 1350.1.1
		to = 1450.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:kutna_hora
	}

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_silver.dds"

	option = {
		name = flavor_boh.40.a
		change_gold_effect = { scale = -6 }
		location:kutna_hora = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
			if = {
				limit = { is_full_expanded_rgo = no }
				change_max_raw_material_workers = 3
			}
			else = {
				add_location_modifier = { 
					modifier = expanded_mines_modifier
					years = 10 
					mode = add_and_extend 
				}
			}
		}
		custom_tooltip = flavor_boh.40.a.tt
		set_variable = prevent_kutna_hora_flood
	}

	option = {
		name = flavor_boh.40.b
		add_prestige = prestige_mild_penalty
	}
}
```