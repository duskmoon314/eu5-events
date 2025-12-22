## [flavor_mor.31] 古奇部落的崛起

**时间范围**：1600.1.1 - 1821.1.1（每月 2% 概率）

**触发条件**：
- 国家文化构成中，属于“柏柏尔文化组”的文化人口比例超过 25%。
- 国家已拥有“杰什军队”时代进步。

**关键效果**：
- **选项 A**：
  - 解锁建筑类型：`guich_garrison`（古奇驻军）。
  - 社会价值观“进攻性与防御性”向左移动（倾向于防御性）。
- **选项 B**：
  - 社会价值观“进攻性与防御性”向右移动（倾向于进攻性）。
  - 为国家主流文化添加“温和的文化影响力加成”和“温和的文化传统加成”。

**背景介绍**：
在摩洛哥的历史上，柏柏尔部落，特别是被称为“古奇”的军事部落，长期扮演着重要角色。他们既是地方防御的支柱，也是中央政权需要谨慎对待的力量。进入17世纪后，随着摩洛哥中央集权的加强和军事改革的推进，如何整合与利用这些传统部落军事力量，成为统治者面临的关键抉择。是强化他们的防御驻军角色以稳定边疆，还是引导其文化转向更具进攻性的扩张模式，将深刻影响国家的军事战略与社会结构。

**完整事件代码**：
```pdx
flavor_mor.31 = {
	type = country_event
	title = flavor_mor.31.title
	desc = flavor_mor.31.desc

	dynamic_historical_event = {
		tag = MOR
		from = 1600.1.1
		to = 1821.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:peasants background = pop_type:peasants }
	}

	trigger = {
		culture_group_percentage_in_country = {
			culture_group = culture_group:amazigh_group
			value > 0.25
		}
		has_advance = jaysh_armies_advance
	}

	option = {
		name = flavor_mor.31.a

		unlock_building_effect = {
			type = guich_garrison
		}

		change_societal_value = {
			type = offensive_vs_defensive
			value = societal_value_move_to_left
		}
	}

	option = {
		name = flavor_mor.31.b

		change_societal_value = {
			type = offensive_vs_defensive
			value = societal_value_move_to_right
		}

		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
			add_cultural_tradition = cultural_tradition_mild_bonus
		}
	}
}
```