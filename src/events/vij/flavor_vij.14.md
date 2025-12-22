## flavor_vij.14 维查耶纳伽尔王朝的奠基者

**时间范围**：1337.1.1 - 1400.1.1，每月 25% 概率

**触发条件**：
- 国家为维查耶纳伽尔（VIJ）。
- 当前统治者是人物 `vij_harihara_sangama`（诃里诃罗·桑伽马）或人物 `vij_bukka_raya_sangama`（布卡·拉亚·桑伽马）。

**关键效果**：
- **选项 A**：
    - 为当前统治者（即触发事件时的统治者）添加一个名为 `vij_arirayavibhada` 的人物修正，持续时间为永久（`years = -1` 且 `mode = add_and_extend`）。

**背景介绍**：
此事件标志着维查耶纳伽尔帝国（又称毗奢耶那伽罗王朝）早期关键统治者的登场。诃里诃罗一世和他的兄弟布卡一世被认为是帝国的共同奠基者，他们从德里苏丹国的统治下解放了南印度，并建立了这个将成为南印度次大陆主导力量长达数个世纪的强大印度教帝国。事件发生在帝国初建和巩固的关键时期。

**完整事件代码**：
```pdx
flavor_vij.14 = {
	type = country_event
	title = flavor_vij.14.title
	desc = flavor_vij.14.desc

	historical_info = flavor_vij.14.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VIJ
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 25
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		OR = {
			character:vij_harihara_sangama = {
				is_ruler = yes
			}
			character:vij_bukka_raya_sangama = {
				is_ruler = yes
			}
		}
	}

	immediate = {
		event_illustration_government_estate_effect = yes
		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.14.a

		scope:target_character ?= {
			add_character_modifier = {
				modifier = vij_arirayavibhada
				years = -1
				mode = add_and_extend
			}
		}
	}
}
```