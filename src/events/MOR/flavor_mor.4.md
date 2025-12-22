## flavor_mor.4 穆莱·伊德里斯二世扎维耶

**时间范围**：1480.1.1 - 1500.1.1，每月 5% 概率触发

**触发条件**：
*   事件仅能触发一次。
*   仅限国家标签为 `MOR`（摩洛哥）的国家。
*   事件在指定时间范围内随机触发。

**关键效果**：
*   **选项 A (flavor_mor.4.a) - 历史选项**
    *   社会思潮变化：神秘主义 vs 法学，向“神秘主义”方向移动。
    *   在非斯地区创建一处圣地：
        *   名称：穆莱·伊德里斯二世扎维耶
        *   类型：圣祠
        *   重要性：1
        *   适用宗教：逊尼派、什叶派、伊巴德派
    *   在非斯地区随机选取一个属于本国、类型为“神职人员”的人口，为其添加“重度满意度加成”。
*   **选项 B (flavor_mor.4.b)**
    *   社会思潮变化：神秘主义 vs 法学，向“法学”方向轻微移动。
    *   在非斯地区随机选取一个属于本国、类型为“神职人员”的人口，为其添加“轻度满意度惩罚”。

**背景介绍**：
15世纪末，摩洛哥瓦塔斯王朝时期，位于非斯的穆莱·伊德里斯二世陵墓（扎维耶）的重要性日益凸显。伊德里斯二世是摩洛哥伊德里斯王朝的奠基人，被尊为圣徒。此事件反映了当时统治者如何通过资助和提升这一宗教圣地的地位，来争取宗教势力（乌理玛和苏菲教团）的支持，从而巩固自身统治合法性，并影响社会在神秘主义与正统法学之间的思潮倾向。

**完整事件代码**：
```pdx
flavor_mor.4 = {
	type = country_event

	title = flavor_mor.4.title
	desc = flavor_mor.4.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1480.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		location:fez = {
			save_scope_as = target_location
			event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		}
	}

	option = {
		name = flavor_mor.4.a
		historical_option = yes

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_left }
		scope:target_location = {
			create_holy_site = {
				name = zawiya_of_moulay_idris_ii
				type = shrine
				importance = 1
				location = this
				religions = { religion:sunni religion:shia religion:ibadi }
			}
			random_pop = {
				limit = {
					owner = root
					pop_type = pop_type:clergy
				}
				add_pop_satisfaction = pop_satisfaction_severe_bonus
			}
		}
	}
	option = {
		name = flavor_mor.4.b
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
		scope:target_location = {
			random_pop = {
				limit = {
					owner = root
					pop_type = pop_type:clergy
				}
				add_pop_satisfaction = pop_satisfaction_mild_penalty
			}
		}
	}
}
```