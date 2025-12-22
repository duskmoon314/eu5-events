## flavor_mor.12 摩洛哥首都确立

**时间范围**：1380.1.1 - 1600.1.1，每月 5% 概率触发

**触发条件**：
- 国家必须同时拥有以下四个地区：
  - 非斯 (fez)
  - 马拉喀什 (marrakesh)
  - 梅克内斯 (meknes)
  - 拉巴特 (rabat)

**关键效果**：
- **选项 A (历史选项)**：如果非斯不是首都，则将首都迁至非斯，并为非斯地区提供一次“发展度大幅提升”修正。
- **选项 A2 (历史选项)**：如果非斯已是首都，则国家“中央化 vs 地方分权”的社会价值观向左移动（趋向地方分权），并为非斯地区提供一次“发展度大幅提升”修正。
- **选项 B**：如果马拉喀什不是首都，则将首都迁至马拉喀什，并为马拉喀什地区提供一次“发展度大幅提升”修正。
- **选项 B2**：如果马拉喀什已是首都，则国家“中央化 vs 地方分权”的社会价值观向左移动（趋向地方分权），并为马拉喀什地区提供一次“发展度大幅提升”修正。
- **选项 C**：如果梅克内斯不是首都，则将首都迁至梅克内斯，并为梅克内斯地区提供一次“发展度大幅提升”修正。
- **选项 C2**：如果梅克内斯已是首都，则国家“中央化 vs 地方分权”的社会价值观向左移动（趋向地方分权），并为梅克内斯地区提供一次“发展度大幅提升”修正。
- **选项 D**：如果拉巴特不是首都，则将首都迁至拉巴特，并为拉巴特地区提供一次“发展度大幅提升”修正。
- **选项 D2**：如果拉巴特已是首都，则国家“中央化 vs 地方分权”的社会价值观向左移动（趋向地方分权），并为拉巴特地区提供一次“发展度大幅提升”修正。

**背景介绍**：
在14至16世纪，摩洛哥的马林王朝及随后的萨阿德王朝时期，国家的政治中心并不固定。非斯、马拉喀什、梅克内斯和拉巴特等主要城市都曾作为或争夺过首都的地位。这一事件模拟了摩洛哥统治者在其控制核心区域后，选择并巩固一个永久性行政中心的历史进程。首都的选定不仅关乎政治权威的象征，也深刻影响着国家治理的集权程度与选定城市的发展轨迹。

**完整事件代码**：
```plaintext
flavor_mor.12 = {
	type = country_event
	title = flavor_mor.12.title
	desc = flavor_mor.12.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1380.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:fez
		owns = location:marrakesh
		owns = location:meknes
		owns = location:rabat
	}

	option = {
		name = flavor_mor.12.a
		historical_option = yes
		trigger = {
			location:fez = { is_capital = no }
		}
		set_capital = location:fez
		location:fez = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.a2
		historical_option = yes
		trigger = {
			location:fez = { is_capital = yes }
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		location:fez = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.b
		trigger = {
			location:marrakesh = { is_capital = no }
		}
		set_capital = location:marrakesh
		location:marrakesh = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.b2
		trigger = {
			location:marrakesh = { is_capital = yes }
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		location:marrakesh = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.c
		trigger = {
			location:meknes = { is_capital = no }
		}
		set_capital = location:meknes
		location:meknes = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.c2
		trigger = {
			location:meknes = { is_capital = yes }
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		location:meknes = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.d
		trigger = {
			location:rabat = { is_capital = no }
		}
		set_capital = location:rabat
		location:rabat = {
			change_development = development_severe_bonus
		}
	}
	option = {
		name = flavor_mor.12.d2
		trigger = {
			location:rabat = { is_capital = yes }
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		location:rabat = {
			change_development = development_severe_bonus
		}
	}
}
```