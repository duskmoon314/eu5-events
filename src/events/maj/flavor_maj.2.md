## [flavor_maj.2] 加查·玛达的帕拉帕誓言

### 时间范围
**1337.1.1 - 1350.6.1**，在此期间每月有 **5%** 的概率触发。

### 触发条件
- 存在ID为 `maj_gajah_mada` 的角色。
- 该角色 `maj_gahah_mada` 必须存活，并且其所有者是触发事件的国家。
- 国家未处于战争中。
- 国家未处于破产状态。

### 关键效果
**选项：** `flavor_maj.2.a`
- 为角色 `maj_gajah_mada` 添加一个名为 `maj_sumpah_palapa_modifier` 的角色修正。
- 该修正的持续时间为 **-1年**，模式为 `add_and_extend`（添加并延长现有修正）。

### 背景介绍
该事件模拟了满者伯夷帝国首相加查·玛达著名的“帕拉帕誓言”。根据传说，加查·玛达在1336年左右立下誓言，在征服整个努山塔拉群岛（即马来群岛）之前，他将不会享受任何香料或美味佳肴。这一誓言象征着他统一群岛、扩张满者伯夷势力的雄心壮志，并成为其后续军事与政治生涯的核心驱动力。本事件标志着这一关键历史承诺的正式确立。

### 完整事件代码
```txt
flavor_maj.2 = {  #Gajah Mada's Sumpah Palapa
	type = country_event
	title = flavor_maj.2.title
	desc = flavor_maj.2.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAJ
		from = 1337.1.1
		to = 1350.6.1
		monthly_chance = 5
	}
	trigger = {
		exists = character:maj_gajah_mada
		character:maj_gajah_mada = {
			is_alive = yes
			owner = root
		}
		at_war = no
		is_during_bankruptcy = no
	}

	immediate = {
		character:maj_gajah_mada = { save_scope_as = target_character }
		ruler_or_regent = { save_scope_as = target_character2 }
	}

	option = {
		name = flavor_maj.2.a

		scope:target_character = {
			add_character_modifier = {
				modifier = maj_sumpah_palapa_modifier
				years = -1
				mode = add_and_extend
			}
		}

	}
}
```