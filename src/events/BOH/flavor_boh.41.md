## flavor_boh.41 库特纳霍拉洪水

### 时间范围
**1490.1.1 - 1600.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家拥有库特纳霍拉地区。
- 国家未拥有变量 `prevent_kutna_hora_flood`。

### 关键效果
**选项 A** (`flavor_boh.41.a`)：
- 国库减少 **6** 金币。
- 库特纳霍拉地区：
  - 发展度遭受 **轻微惩罚**。
  - 繁荣度遭受 **严重惩罚**。

**选项 B** (`flavor_boh.41.b`)：
- 库特纳霍拉地区：
  - 发展度遭受 **严重惩罚**。
  - 繁荣度遭受 **极端惩罚**。

### 背景介绍
库特纳霍拉是波希米亚王国重要的银矿中心，其矿业繁荣对地区经济至关重要。在15世纪末至16世纪期间，该地区矿井曾因地下水涌入而发生严重洪灾，导致采矿活动中断，并对当地的发展和繁荣造成了长期负面影响。此事件模拟了洪水灾害对矿业城镇的经济冲击。

### 完整事件代码
```pdx
flavor_boh.41 = { # The Flooding of Kutná Hora
	type = country_event
	title = flavor_boh.41.title
	desc = flavor_boh.41.desc
	historical_info = flavor_boh.41.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BOH
		from = 1490.1.1
		to = 1600.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:kutna_hora
		NOT = { has_variable = prevent_kutna_hora_flood }
	}

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_silver.dds"

	option = {
		name = flavor_boh.41.a
		change_gold_effect = { scale = -6 }
		location:kutna_hora = {
			change_development = development_weak_penalty
			change_prosperity = prosperity_severe_penalty
		}
	}

	option = {
		name = flavor_boh.41.b
		location:kutna_hora = {
			change_development = development_severe_penalty
			change_prosperity = prosperity_radical_penalty
		}
	}
}
```