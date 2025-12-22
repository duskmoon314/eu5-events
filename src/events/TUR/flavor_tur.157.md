## flavor_tur.157 可疑社团

**时间范围**：1700.1.1 - 1837.1.1（每月 5% 概率触发）

**触发条件**：
- 国家为 `TUR`（奥斯曼帝国）。
- 社会价值观 `serfdom_vs_free_subjects`（农奴制 vs 自由民）的数值大于或等于 0。

**关键效果**：

**选项 A：`flavor_tur.157.a`（历史选项）**
- **主要影响**：
  - 社会价值观 `serfdom_vs_free_subjects` 向“左”轻微移动（即向农奴制方向）。
  - 社会价值观 `mysticism_vs_jurisprudence`（神秘主义 vs 法学）向“右”微小移动（即向法学方向）。
  - 国家稳定度：小幅下降。
  - 阶层满意度：
    - `burghers_estate`（市民阶层）：小幅下降。
    - `clergy_estate`（神职人员阶层）：小幅上升。
- **特殊说明**：此选项附带一个自定义提示 `freemasons_banned.tt`。

**选项 B：`flavor_tur.157.b`**
- **主要影响**：
  - 社会价值观 `serfdom_vs_free_subjects` 向“右”轻微移动（即向自由民方向）。
  - 国家稳定度：小幅上升。
  - 阶层满意度：
    - `clergy_estate`（神职人员阶层）：小幅下降。
    - `burghers_estate`（市民阶层）：小幅上升。

**背景介绍**：
在18世纪至19世纪初，奥斯曼帝国面临着内部社会结构变革的压力。随着启蒙思想在欧洲的传播和秘密社团（如共济会）活动的兴起，帝国统治阶层对这些可能动摇传统秩序和宗教权威的“可疑社团”产生了警惕。此事件反映了奥斯曼帝国在现代化与保守传统之间、在加强中央控制与允许社会自由度之间的艰难抉择。选择镇压社团可能巩固传统势力但激化社会矛盾，而选择容忍则可能促进社会流动但削弱传统权威。

**完整事件代码**：
```plaintext
flavor_tur.157 = { #Suspicious Societies
	type = country_event
	title = flavor_tur.157.title
	desc = flavor_tur.157.desc

	historical_info = flavor_tur.157.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1700.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		societal_value:serfdom_vs_free_subjects >= 0

	}

	option = {
		name = flavor_tur.157.a
		historical_option = yes

		custom_tooltip = freemasons_banned.tt

		change_societal_value = {
			type = serfdom_vs_free_subjects
			value = societal_value_minor_move_to_left
		}

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }

		add_stability = stability_weak_penalty

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}

	option = {
		name = flavor_tur.157.b

		change_societal_value = {
			type = serfdom_vs_free_subjects
			value = societal_value_minor_move_to_right
		}

		add_stability = stability_weak_bonus

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }

	}
}
```