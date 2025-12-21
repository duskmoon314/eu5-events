## flavor_ara.102 波布莱特修道院皇家万神殿

**时间范围**：1315.1.1 - 1365.1.1（每月 5% 概率）

**触发条件**：
- 当前时代为文艺复兴时代。
- 拥有塔拉戈纳地区。
- 塔拉戈纳地区内存在名为“波布莱特修道院”的艺术品。

**关键效果**：
- **选项 A (历史选项)**：
  - 文化获得轻微的文化影响力加成。
  - 获得微弱的威望加成。
  - 损失金钱（规模系数 -2）。
  - 教士阶层获得轻微的阶层满意度加成。
  - 艺术品“波布莱特修道院”的艺术品质提升 10 点。
- **选项 B**：
  - 获得轻微的威望惩罚。
  - 贵族阶层获得微弱的阶层满意度惩罚。

**背景介绍**：
该事件模拟了阿拉贡王国在文艺复兴时期，围绕塔拉戈纳地区的波布莱特修道院进行扩建或修缮，特别是将其作为王室陵寝（皇家万神殿）的历史决策。这通常涉及与教士阶层的合作、资金的投入以及对国家文化和威望的影响。

**完整事件代码**：
```pdx
flavor_ara.102 = { #The Royal Pantheon of Poblet Abbey
	type = country_event
	title = flavor_ara.102.title
	desc = flavor_ara.102.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = ARA
		from = 1315.1.1
		to = 1365.1.1
		monthly_chance = 5
	}

	trigger = {
		current_age = age_2_renaissance
		owns = location:tarragona
		location:tarragona = {
			any_work_of_art_in_location = {
				this = work_of_art:poblet_abbey
			}
		}
	}
	
	illustration_tags = {
		10 = regular
		10 = exterior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:tarragona = {
			save_scope_as = target_location
		}
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ara.102.a

		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}
		add_prestige = prestige_weak_bonus
		change_gold_effect = { scale = -2 }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		work_of_art:poblet_abbey = { change_art_quality = 10 }
	}

	option = {
		name = flavor_ara.102.b

		add_prestige = prestige_mild_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_penalty }
	}
}
```