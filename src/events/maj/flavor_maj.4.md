## flavor_maj.4 加查·玛达的帕拉帕誓言

**时间范围**：1337.1.1 - 1360.6.1（每月 25% 概率）

**触发条件**：
- 国家为满者伯夷（MAJ）。
- 角色 `maj_hayam_wuruk` 是继承人，且年龄大于等于16岁。
- 国家未处于战争状态。

**关键效果**：
- **选项 A (flavor_maj.4.a)**：
  - 将继承人（`maj_hayam_wuruk`）设为新统治者。
  - 如果新统治者的行政能力（adm）低于75，则增加20点。
  - 如果新统治者的外交能力（dip）低于75，则增加20点。
  - 如果新统治者的军事能力（mil）低于75，则增加20点。
  - 获得极大的稳定度加成（`stability_extreme_bonus`）。
- **选项 B (flavor_maj.4.b)**：
  - 获得温和的政府点数加成（`government_power_mild_bonus`）。

**背景介绍**：
此事件模拟了满者伯夷帝国历史上著名的“帕拉帕誓言”。加查·玛达是满者伯夷的传奇首相，他在继承人哈亚姆·乌鲁克成年之际，立下誓言，宣称在征服整个群岛之前不会享受任何世俗享乐。这一事件标志着满者伯夷进入了一个雄心勃勃的扩张时期，并巩固了加查·玛达作为帝国核心政治人物的地位。游戏中的选项反映了玩家是选择遵循历史，让哈亚姆·乌鲁克提前登基并获得强大加成，还是选择更为保守的路径，通过政府改革来增强国力。

**完整事件代码**：
```pdx
flavor_maj.4 = {  #Gajah Mada's Sumpah Palapa
	type = country_event
	title = flavor_maj.4.title
	desc = flavor_maj.4.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAJ
		from = 1337.1.1
		to = 1360.6.1
		monthly_chance = 25
	}
	trigger = {
		character:maj_hayam_wuruk = {
			is_heir = yes
			age_in_years >= 16
		}
		at_war = no
	}

	immediate = {
		heir = { save_scope_as = target_character }
		ruler_or_regent = { save_scope_as = target_character2 }
	}

	option = {
		name = flavor_maj.4.a

		set_new_ruler = scope:target_character

		if = {
			limit = {
				scope:target_character.adm < 75
			}
			scope:target_character = {
				add_adm = 20
			}
		}
		if = {
			limit = {
				scope:target_character.dip < 75
			}
			scope:target_character = {
				add_dip = 20
			}
		}
		if = {
			limit = {
				scope:target_character.mil < 75
			}
			scope:target_character = {
				add_mil = 20
			}
		}

		add_stability = stability_extreme_bonus
	}

	option = {
		name = flavor_maj.4.b

		add_government_power = government_power_mild_bonus
	}
}
```