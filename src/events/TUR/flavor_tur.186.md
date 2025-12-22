## flavor_tur.186 科贾巴什制度

**时间范围**：1500.1.1 - 1600.1.1（每月 3% 概率）

**触发条件**：
- 国家标签为 **TUR**（奥斯曼帝国）。
- 控制 **巴尔干地区 (balkan_region)** 至少 50% 的可拥有省份。
- 国家宗教属于 **穆斯林宗教组 (religion_group:muslim)**。

**关键效果**：
- **选项 A (flavor_tur.186.a)**：
  - 解锁建筑效果：类型为 `tur_kodjabashi_office`（科贾巴什办公室）。
  - 改变社会价值观：`centralization_vs_decentralization`（中央集权 vs 地方分权）向 **右侧** 移动（即倾向于加强中央集权）。

- **选项 B (flavor_tur.186.b)**：
  - 改变社会价值观：`centralization_vs_decentralization`（中央集权 vs 地方分权）向 **左侧** 发生 **巨大移动**（即显著倾向于地方分权）。

**背景介绍**：
在16世纪，奥斯曼帝国巩固了对巴尔干地区的统治。为了管理这片新征服的、人口构成复杂的领土，帝国需要建立有效的行政体系。科贾巴什（Kodjabashi）制度便是在此背景下产生的一种地方治理模式，通常指由帝国中央任命或认可的地方显贵或首领，负责税收、治安等事务。这一制度的推行与否，直接关系到帝国在巴尔干是采取强化中央直接控制的策略，还是依赖并强化地方精英的半自治权力，是帝国中央集权与地方分权博弈的体现。

**完整事件代码**：
```pdx
flavor_tur.186 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.186.title
	desc = flavor_tur.186.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		region:balkan_region = {
			any_ownable_location_in_region = {
				percent >= 0.5
				owner ?= root
			}
		}

		religion.group = religion_group:muslim
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tur.186.a

		unlock_building_effect = {
			type = tur_kodjabashi_office
		}

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
	}

	option = {
		name = flavor_tur.186.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_huge_move_to_left
		}
	}
}
```