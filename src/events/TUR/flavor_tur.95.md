## flavor_tur.95 真正的皇帝

**时间范围**：1537.1.1 - 1737.1.1（每月 15% 概率）
**触发条件**：
- 国家拥有统治者。
- 政府权力低于 70。
- 国家等级为帝国。
- 政府类型为君主制。
- 国内基督教宗教组人口比例大于 0。
- 拥有变量 `dilsiz`。
- 拥有君士坦丁堡地区。

**关键效果**：
- **选项 A (历史选项)**：
  - 花费大量金钱（规模 -3）。
  - 国内所有基督教信仰的民众获得少量满意度加成。
  - 随机效果：
    - 40% 概率：获得少量政府权力。
    - 60% 概率：获得大量政府权力。
- **选项 B**：
  - 花费少量金钱（规模 -1）。
  - 获得少量政府权力。
- **选项 C**：
  - 教士阶层满意度增加 0.15。

**背景介绍**：
在奥斯曼帝国时期，苏丹作为帝国的最高统治者，其权力和合法性不仅来源于军事征服和行政体系，也与其对帝国内部多元宗教群体的统治策略密切相关。尤其是在帝国达到鼎盛、疆域横跨欧亚非三大洲后，如何平衡伊斯兰主体与庞大的基督教人口之间的关系，是维持帝国稳定和巩固“皇帝”头衔合法性的关键。此事件模拟了苏丹通过向基督教臣民示好或采取其他内部手段，来巩固自身作为“唯一真正皇帝”的权威，并应对政府权力不足的挑战。

**完整事件代码**：
```plaintext
flavor_tur.95 = { #The One True Emperor
	type = country_event
	title = flavor_tur.95.title
	desc = flavor_tur.95.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1737.1.1
		monthly_chance = 15
	}

	historical_info = flavor_tur.95.historical_info

	trigger = {

		has_ruler = yes

		government_power < 70

		country_rank = country_rank:rank_empire

		government_type = government_type:monarchy

		"religion_group_percentage_in_country(religion_group:christian)" > 0

		has_variable = dilsiz

		owns = location:constantinople

	}

	immediate =  {

		root.ruler = { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_tur.95.a
		historical_option = yes

		change_gold_effect = { scale = -3 }

		custom_tooltip = {
			text = christian_support.tt
			every_owned_location = {
				every_pop = {
					limit = {
						owner = root
						religion.group = religion_group:christian
					}
					add_pop_satisfaction = pop_satisfaction_mild_bonus
				}
			}
		}

		random_list = {

			40 = {
				add_government_power = government_power_mild_bonus
			}
			60 = {
				add_government_power = government_power_severe_bonus
			}
		}
	}

	option = {
		name = flavor_tur.95.b

		change_gold_effect = { scale = -1 }

		add_government_power = government_power_mild_bonus
	}

	option = {
		name = flavor_tur.95.c

		add_estate_satisfaction = { type = estate_type:clergy_estate value = 0.15 }
	}
}
```