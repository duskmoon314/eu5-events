## [flavor_tur.195] 塞萨利东正教起义

**时间范围**  
1600.1.1 - 1700.1.1（每月 2% 概率）

**触发条件**  
- 国家完全拥有塞萨利省份（province_definition:thessaly_province）
- 国家宗教不是东正教（religion != religion:orthodox）
- 塞萨利省份中，东正教人口比例超过 50%（"religion_percentage(religion:orthodox)" > 0.5）

**关键效果**  
- **选项 A（flavor_tur.195.a）**  
  - 创建一个名为“thessaly_revolt”的宗教类别叛军，信仰东正教
  - 塞萨利省份内所有由玩家控制的地区，其所有人口将：
    - 获得“pop_satisfaction_ultimate_penalty”（人口满意度终极惩罚）
    - 改变效忠对象至该叛军（scope:thessaly_revolt）

- **选项 B（flavor_tur.195.b）**  
  - 塞萨利省份内所有地区控制度遭受“control_ultimate_penalty”（控制度终极惩罚）

**背景介绍**  
在 17 世纪，奥斯曼帝国统治下的塞萨利地区，东正教人口占多数。当中央政府宗教政策与当地主流信仰冲突，且对地方控制不足时，长期积累的宗教与社会矛盾可能爆发为大规模起义，威胁帝国在该地区的统治稳定。此事件模拟了帝国边疆因宗教人口结构引发的治理危机。

**完整事件代码**
```plaintext
flavor_tur.195 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.195.title
	desc = flavor_tur.195.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1600.1.1
		to = 1700.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		own_entire_province = province_definition:thessaly_province
		religion != religion:orthodox
		province:thessaly_province = {
			"religion_percentage(religion:orthodox)" > 0.5
		}
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tur.195.a

		create_rebel = {
			category = religious
			religion = religion:orthodox
			name = thessaly_revolt
			save_scope_as = thessaly_revolt
		}

		custom_tooltip = {
			text = tur_all_of_thessaly_will_join_revolt
			province_definition:thessaly_province = {
				every_location_in_province_definition = {
					limit = {
						owner ?= root
					}
					every_pop = {
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:thessaly_revolt
					}
				}
			}
		}
	}

	option = {
		name = flavor_tur.195.b

		province_definition:thessaly_province = {
			every_location_in_province_definition = {
				change_control = control_ultimate_penalty
			}
		}
	}
}
```