## flavor_dlh.23 德里苏丹国艺术创作

**时间范围**：1490.1.1 - 1550.1.1（每月 2% 概率）

**触发条件**：
- 国家为德里苏丹国（DLH）。
- 国家威望至少为 50。
- 当前统治者或摄政拥有“学者”特质。

**关键效果**：
- **选项 A (flavor_dlh.23.a)**：
  - 在首都创作一部名为“lahdjat_sikandar_shahi_wa_lata_if_i_la_mutanahi”的戏剧艺术品，品质为 75。
  - 国家损失一定数量的金钱（`change_gold_effect = { scale = -1 }`）。
  - 触发事件的统治者或摄政获得持续 5 年的角色修正“dlh_artistic_burnout”。
- **选项 B (flavor_dlh.23.b)**：
  - 国家损失少量威望（`add_prestige = prestige_mild_penalty`）。

**背景介绍**：
此事件模拟了德里苏丹国在1490年至1550年间，由一位学识渊博的统治者或摄政推动宫廷艺术发展的情景。当国家声望卓著且君主具备学者素养时，可能选择资助一项重大的艺术创作项目。这既可能催生流芳百世的杰作，并给创作者带来长期影响，也可能因资源分配问题导致声望受损。

**完整事件代码**：
```plaintext
flavor_dlh.23 = {
	type = country_event
	title = flavor_dlh.23.title
	desc = flavor_dlh.23.desc

	illustration_tags = {
		10 = interior
		10 = regular
	}

	dynamic_historical_event = {
		tag = DLH
		from = 1490.1.1
		to = 1550.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		prestige >= 50
		ruler_or_regent ?= {
			has_trait = scholar
		}	
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:clergy_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}	
	}

	option = {
		name = flavor_dlh.23.a
		
		capital ?= {
			create_art = {
				key = lahdjat_sikandar_shahi_wa_lata_if_i_la_mutanahi
				quality = 75
				type = work_of_art_type:play
			}
		}
		
		change_gold_effect = { scale = -1 }

		scope:target_character = {
			add_character_modifier = {
				mode = add_and_extend
				modifier = dlh_artistic_burnout
				years = 5
			}
		}
	}

	option = {
		name = flavor_dlh.23.b
		
		add_prestige = prestige_mild_penalty
	}
}
```