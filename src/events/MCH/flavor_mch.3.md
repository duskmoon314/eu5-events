## flavor_mch.3 满洲入关与战略转向

**时间范围**：1645.1.1 - 1660.1.1（每月 5% 概率触发）

**触发条件**：
- 国家文化为 `jurchen_culture`（女真文化）。
- 完全控制 `beiping_area`（北平地区）。
- 完全控制 `yannan_area`（燕南地区）。
- 完全控制 `yanbei_area`（燕北地区）。

**关键效果**：
- **选项 A (flavor_mch.3.a) - 历史选项**：
  - 社会价值观 `land_vs_naval`（陆权 vs 海权）向“左”（陆权）方向移动。
  - 社会价值观 `offensive_vs_defensive`（进攻 vs 防御）轻微向“左”（进攻）方向移动。
  - 社会价值观 `quality_vs_quantity`（质量 vs 数量）轻微向“左”（质量）方向移动。
- **选项 B (flavor_mch.3.b)**：
  - 社会价值观 `offensive_vs_defensive`（进攻 vs 防御）轻微向“右”（防御）方向移动。

**背景介绍**：
该事件模拟了清朝（满洲）在1644年入关并逐步巩固对华北地区控制后的关键决策点。在成功占领北平及周边战略要地后，新生的清政权面临着如何定义其帝国未来军事与战略方向的选择。是延续其传统的、以精锐骑兵和进攻性战术为核心的军事体系，还是根据新征服的广大领土和复杂局势，调整其军事理念？这一选择将深刻影响清朝后续的军事组织、战争方式乃至国家发展轨迹。

**完整事件代码**：
```pdx
flavor_mch.3 = {
	type = country_event
	title = flavor_mch.3.title
	desc = flavor_mch.3.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = MCH
		tag = CHI
		from = 1645.1.1
		to = 1660.1.1
		monthly_chance = 5
	}

	trigger = {
		culture = culture:jurchen_culture
		own_entire_area = area:beiping_area
		own_entire_area = area:yannan_area
		own_entire_area = area:yanbei_area
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}

	option = {
		name = flavor_mch.3.a
		historical_option = yes
		change_societal_value = { type = land_vs_naval value = societal_value_move_to_left }
		change_societal_value = { type = offensive_vs_defensive value = societal_value_minor_move_to_left }
		change_societal_value = { type = quality_vs_quantity value = societal_value_minor_move_to_left }
	}
	
	option = {
		name = flavor_mch.3.b
		change_societal_value = { type = offensive_vs_defensive value = societal_value_minor_move_to_right }
	}
}
```