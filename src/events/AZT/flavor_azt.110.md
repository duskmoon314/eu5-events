## flavor_azt.110 贵族权力与中央集权

**时间范围**：1470.1.1 - 1500.1.1（每月 5% 概率触发）

**触发条件**：
- 国家拥有至少10个非农村省份。
- 国家不是附庸国。

**关键效果**：
- **选项 A** (`flavor_azt.110.a`)：使社会价值观“中央集权 vs 地方分权”向左移动（即倾向于地方分权）。
- **选项 B** (`flavor_azt.110.b`)：使社会价值观“中央集权 vs 地方分权”向右移动（即倾向于中央集权）。

**背景介绍**：
在15世纪末期，随着特诺奇蒂特兰（阿兹特克帝国首都）及周边城市的发展，帝国面临着如何治理日益扩大的领土和人口的关键抉择。一方面，强大的地方贵族（皮皮尔廷）在各省份拥有传统权力和影响力，维持地方自治有助于稳定；另一方面，中央集权能够加强皇帝（特拉托阿尼）的权威，更有效地动员资源进行军事扩张和大型工程建设。此事件反映了阿兹特克帝国在快速扩张过程中，中央政权与地方贵族势力之间的权力博弈。

**完整事件代码**：
```pdx
flavor_azt.110 = {
	type = country_event
	title = flavor_azt.110.title
	desc = flavor_azt.110.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TNC
		from = 1470.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	trigger = {
		num_of_non_rural >= 10
		is_subject = no
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_azt.110.a
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
	}
	option = {
		name = flavor_azt.110.b
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
	}
}
```