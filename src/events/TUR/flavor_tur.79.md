## [flavor_tur.79] 阿拉伯沙龙

**时间范围**：1437.1.1 - 1737.1.1，每月 5% 概率触发

**触发条件**：
- 宫廷语言为土耳其语
- 国内阿拉伯语人口比例 ≥ 20%
- 拥有至少一个位于新月地区或埃及地区的省份

**关键效果**：
- **选项 A (flavor_tur.79.a)**
  - 历史选项
  - 获得少量政府力量加成

- **选项 B (flavor_tur.79.b)**
  - 减少少量金钱
  - 获得少量威望加成
  - 社会价值观向“精神主义”方向轻微偏移

- **选项 C (flavor_tur.79.c)**
  - 承受少量稳定度惩罚
  - 将宫廷语言设置为古典阿拉伯语方言

**背景介绍**：
在奥斯曼帝国统治时期，尤其是在其疆域扩张至阿拉伯世界后，阿拉伯语及其承载的丰富文化、学术传统对帝国精英阶层产生了深远影响。阿拉伯沙龙作为一种文化交流场所，在宫廷和知识界兴起，成为土耳其语精英与阿拉伯学者、诗人、神学家互动的重要平台。这一事件反映了奥斯曼帝国境内多语言、多文化交融的现象，以及统治阶层在面对强势的阿拉伯-伊斯兰文化遗产时可能采取的不同策略：是吸收其精华以增强统治智慧，是投入资源赞助文化活动以提升声望，还是直接采用其语言以更深入地整合被征服地区。

**完整事件代码**：
```pdx
flavor_tur.79 = { #The Arabic Salons
	type = country_event
	title = flavor_tur.79.title
	desc = flavor_tur.79.desc

	historical_info = flavor_tur.79.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	trigger = {

		court_language = language:turkish_language

		language_percentage_in_country = {
			language = language:arabic_language
			value >= 0.2
		}

		any_owned_location = {
			OR = {
				region = region:crescent_region
				region = region:egypt_region
			}
		}
	}

	option = {
		name = flavor_tur.79.a

		historical_option = yes

		add_government_power = government_power_mild_bonus
	}

	option = {
		name = flavor_tur.79.b

		change_gold_effect = { scale = -1 }

		add_prestige = prestige_weak_bonus

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_right }
	}

	option = {
		name = flavor_tur.79.c

		add_stability = stability_weak_penalty

		set_court_language = dialect:classical_arabic_dialect
	}
}
```