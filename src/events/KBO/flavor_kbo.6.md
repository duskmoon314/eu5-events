## [flavor_kbo.6] 统治者改革倡议

### 时间范围
**1565.1.1 - 1610.1.1**，每月 **4%** 概率触发。

### 触发条件
- 国家为 **KBO**。
- 国家处于 **和平状态**（`at_war = no`）。
- 国家宗教属于 **穆斯林宗教组**（`religion.group = religion_group:muslim`）。
- 当前统治者至少有一项能力（行政、外交或军事）**大于 66**。

### 关键效果
**选项 A：`flavor_kbo.6.a`**
- **历史选项**（`historical_option = yes`）
- 社会价值观调整：
  - `capital_economy_vs_traditional_economy`：小幅向左移动。
  - `quality_vs_quantity`：小幅向左移动。

**选项 B：`flavor_kbo.6.b`**
- 获得 **陆军传统终极加成**（`add_army_tradition = army_tradition_ultimate_bonus`）。
- 社会价值观调整：
  - `land_vs_naval`：向左移动。
  - `quality_vs_quantity`：向左移动。

**选项 C：`flavor_kbo.6.c`**
- 社会价值观调整：
  - `capital_economy_vs_traditional_economy`：大幅向左移动。

**选项 D：`flavor_kbo.6.d`**
- 社会价值观调整：
  - `centralization_vs_decentralization`：向左移动。

### 背景介绍
在16世纪下半叶至17世纪初，KBO国在一位能力出众的统治者领导下，迎来了一个和平与稳定的时期。作为穆斯林世界的一部分，这位统治者利用其卓越的个人才能，在国内发起了一系列改革倡议，旨在调整国家的社会价值观与发展方向。这些改革涉及经济模式、军事建设重点以及中央与地方权力平衡等多个层面，为国家未来的发展道路提供了不同的选择。

### 完整事件代码
```pdx
flavor_kbo.6 = {
	type = country_event
	title = flavor_kbo.6.title
	desc = flavor_kbo.6.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KBO
		from = 1565.1.1
		to = 1610.1.1
		monthly_chance = 4
	}	
	
	illustration_tags = {
        10 = regular
        10 = interior
    }

	trigger = {
		ruler ?= {
			OR = {
				adm > 66
				dip > 66
				mil > 66
			}
		}
		at_war = no
		religion.group = religion_group:muslim
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		ruler = { save_scope_as = target_character }
	}

	option = {
		name = flavor_kbo.6.a
		historical_option = yes
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_minor_move_to_left }
		change_societal_value = { type = quality_vs_quantity value = societal_value_minor_move_to_left }
	}
	option = {
		name = flavor_kbo.6.b
		add_army_tradition = army_tradition_ultimate_bonus
		change_societal_value = { type = land_vs_naval value = societal_value_move_to_left }
		change_societal_value = { type = quality_vs_quantity value = societal_value_move_to_left }
	}
	option = {
		name = flavor_kbo.6.c
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_large_move_to_left }
	}
	option = {
		name = flavor_kbo.6.d
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
	}

	historical_info = flavor_kbo.6.historical_info
}
```