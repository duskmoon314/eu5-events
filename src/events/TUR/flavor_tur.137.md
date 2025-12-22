## flavor_tur.137 虔信法官

**时间范围**：1637.1.1 - 1737.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组。
- 国家**未**拥有阶层特权 `autonomous_kadiluks`。

**关键效果**：
- **选项 A (flavor_tur.137.a) [历史选项]**：
  - 设置一个隐藏变量 `autonomous_kadiluks_flag`。
  - 授予阶层特权 `estate_privilege:autonomous_kadiluks`。
  - 社会价值观 `mysticism_vs_jurisprudence` 向“右”移动。
  - 社会价值观 `spiritualist_vs_humanist` 向“左”轻微移动。

- **选项 B (flavor_tur.137.b)**：
  - 社会价值观 `spiritualist_vs_humanist` 向“右”轻微移动。
  - 社会价值观 `mysticism_vs_jurisprudence` 向“左”微小移动。

**背景介绍**：
此事件反映了奥斯曼帝国在17至18世纪面临的一个核心治理问题：如何平衡中央集权与地方司法自治。卡迪（法官）体系是帝国司法与行政的基石，但地方卡迪的自治权与中央权威之间始终存在张力。该事件迫使统治者做出选择：是正式承认并授予卡迪阶层更大的自治特权以换取稳定（历史选项），还是尝试加强中央控制，维持现状。

**完整事件代码**：
```plaintext
flavor_tur.137 = { #The Judges of the Faithful
	type = country_event
	title = flavor_tur.137.title
	desc = flavor_tur.137.desc

	historical_info = flavor_tur.137.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	trigger = {

		religion.group = religion_group:muslim

		NOT = {
			has_estate_privilege = estate_privilege:autonomous_kadiluks
		}
	}

	option = {
		name = flavor_tur.137.a
		historical_option = yes

		hidden_effect = { set_variable = autonomous_kadiluks_flag }
		grant_estate_privilege = estate_privilege:autonomous_kadiluks

		change_societal_value = { type =mysticism_vs_jurisprudence value = societal_value_move_to_right }

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_left }
	}

	option = {
		name = flavor_tur.137.b

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_right }

		change_societal_value = { type =mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }
	}
}
```