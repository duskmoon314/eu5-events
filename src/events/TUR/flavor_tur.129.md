## flavor_tur.129 阿亚兹马卡皮火灾

**时间范围**：1637.1.1 - 1737.1.1（每月 5% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组。
- 拥有君士坦丁堡地区。
- 君士坦丁堡地区存在至少一个信仰犹太教或属于基督教宗教组的人口。
- 内阁中存在一位拥有“内阁首脑”特质且属于穆斯林宗教组的角色。

**关键效果**：
- **选项 A (历史选项)**：
  - 国家损失一定数量的金钱。
  - 君士坦丁堡发生重大火灾，并为其添加一个持续10年的“重大恢复工作”修正。
  - 触发事件的内阁首脑（大维齐尔）获得3点行政能力。
  - 君士坦丁堡地区所有属于本国、且信仰犹太教或属于基督教宗教组的人口，其满意度受到“极端惩罚”。
- **选项 B**：
  - 君士坦丁堡发生重大火灾。
  - 君士坦丁堡地区所有属于本国、且信仰犹太教或属于基督教宗教组的人口，其满意度获得“显著增益”。

**背景介绍**：
阿亚兹马卡皮火灾是奥斯曼帝国时期君士坦丁堡（伊斯坦布尔）发生的一场重大火灾。火灾对城市造成了严重破坏，尤其影响了非穆斯林社区。事件反映了帝国在应对城市灾难、管理多宗教人口以及平衡财政支出与民众情绪时所面临的挑战。历史选项（选项A）模拟了奥斯曼政府投入资源进行灾后重建，但此举加重了财政负担，并可能因资源分配问题引发非穆斯林人口的不满。另一个选项则代表了更有限的干预措施。

**完整事件代码**：
```pdx
flavor_tur.129 = { #The Ayazmakapi Fire
	type = country_event
	title = flavor_tur.129.title
	desc = flavor_tur.129.desc

	historical_info = flavor_tur.129.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	trigger = {

		religion.group = religion_group:muslim

		owns = location:constantinople

		location:constantinople = {
			any_pop = {
				OR = {
					religion = religion:judaism
					religion.group = religion_group:christian
				}
			}
		}

		any_cabinet_character = {
			AND = {
				has_character_modifier = head_of_the_cabinet_modifier
				religion.group = religion_group:muslim
			}
		}
	}

	immediate = {

		location:constantinople = { save_scope_as = target_location }

		random_cabinet_character = {
			limit = {
				AND = {
					has_character_modifier = head_of_the_cabinet_modifier
					religion.group = religion_group:muslim
				}
			}
			save_scope_as = grand_vizier
		}
	}

	option = {
		name = flavor_tur.129.a
		historical_option = yes

		change_gold_effect = { scale = -1 }

		custom_tooltip = {
			text = constantinople_fire_event.a.tt
 			scope:target_location = {
 				major_fire_damage = yes
 				add_location_modifier = {
 					modifier = major_recovery_effort
 					years = 10
 					mode = add_and_extend
 				}
 			}
 		}

 		scope:grand_vizier = {
 			add_adm = 3
 		}

 		custom_tooltip = {
			text = flavor_tur.129.a.tt
			location:constantinople = {
				every_pop = {
					limit = {
						owner = root
						OR = {
							religion = religion:judaism
							religion.group = religion_group:christian
						}
					}
					add_pop_satisfaction = pop_satisfaction_extreme_penalty
				}
			}
		}
	}

	option = {
		name = flavor_tur.129.b

		custom_tooltip = {
			text = constantinople_fire_event.b.tt
 			scope:target_location = {
 				major_fire_damage = yes
 			}
 		}

 		custom_tooltip = {
			text =  flavor_tur.129.b.tt
			location:constantinople = {
				every_pop = {
					limit = {
						owner = root
						OR = {
							religion = religion:judaism
							religion.group = religion_group:christian
						}
					}
					add_pop_satisfaction = pop_satisfaction_severe_bonus
				}
			}
		}
	}
}
```