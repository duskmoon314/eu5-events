## flavor_tur.148 血染丝绸

**时间范围**：1637.1.1 - 1737.1.1，每月 15% 概率触发

**触发条件**：
- 国家为 **TUR**（奥斯曼帝国）。
- 满足以下至少一项政策或国家修正：
  - 拥有政策 `powerful_harem_policy`（强大的后宫政策）。
  - 拥有政策 `valide_sultan_court_policy`（苏丹皇太后宫廷政策）。
  - 拥有国家修正 `sultanate_of_women`（女性苏丹国）。
- 国家拥有在位统治者。
- 统治者的母亲存在且存活，并且其行政（`adm`）、外交（`dip`）或军事（`mil`）能力至少有一项 ≥ 60。
- 统治者已婚，并且其任意一位存活的配偶的行政、外交或军事能力至少有一项 ≥ 60。

**关键效果**：
- **选项 A (历史选项)**：
  - 由统治者的配偶（哈塞基苏丹）勒死统治者的母亲（瓦利德苏丹）。
  - 哈塞基苏丹获得 +4 外交能力。
  - 国家获得持续 5 年的修正 `war_at_court`（宫廷战争）。
  - 国家稳定度小幅下降（`stability_weak_penalty`）。
- **选项 B**：
  - 由统治者的母亲（瓦利德苏丹）勒死统治者的配偶（哈塞基苏丹）。
  - 瓦利德苏丹获得 +4 外交能力。
  - 统治者获得持续 5 年的角色修正 `forlorn`（孤寂）。
  - 国家稳定度小幅提升（`stability_weak_bonus`）。

**背景介绍**：
在奥斯曼帝国的“女权苏丹国”时期，后宫政治达到顶峰。苏丹的母亲（瓦利德苏丹）与苏丹最宠爱的妻子（哈塞基苏丹）为争夺宫廷内的影响力与对苏丹的控制权，时常展开残酷的权力斗争。这场发生在丝绸帷幕后的斗争，往往以血腥的阴谋和谋杀告终，深刻影响着帝国的政局。

**完整事件代码**：
```pdx
flavor_tur.148 = { #Blood on Silk
	type = country_event
	title = flavor_tur.148.title
	desc = flavor_tur.148.desc

	historical_info = flavor_tur.148.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1737.1.1
		monthly_chance = 15
	}

	trigger = {

		OR = {
       		has_policy = powerful_harem_policy
			has_policy = valide_sultan_court_policy
			has_country_modifier = sultanate_of_women
       	}

		has_ruler = yes

		exists = ruler.mother
        ruler.mother = {
           	is_alive = yes
           	OR = {
           		adm >= 60
           		dip >= 60
           		mil >= 60
           	}
       	}

       	ruler ?= {
			is_married = yes
			any_spouse = {
				is_alive = yes
				OR = {
           			adm >= 60
           			dip >= 60
           			mil >= 60
           		}
			}
		}
	}

	immediate = {

		ruler = { save_scope_as = target_ruler }

		ruler.mother = { save_scope_as = valide_sultan }

        ruler = {
			random_spouse = {
				limit = {
					is_alive = yes
					OR = {
           				adm >= 60
           				dip >= 60
           				mil >= 60
           			}
           		}
				save_scope_as = haseki_sultan
			}
		}
	}

	option = {
		name = flavor_tur.148.a
		historical_option = yes

		kill_character = {
			target = scope:valide_sultan
			reason = strangling
			killer = scope:haseki_sultan
		}

		scope:haseki_sultan = {
			add_dip = 4
		}

		add_country_modifier = { modifier = war_at_court years = 5 mode = add_and_extend }

		add_stability = stability_weak_penalty
	}

	option = {
		name = flavor_tur.148.b

		kill_character = {
			target = scope:haseki_sultan
			reason = strangling
			killer = scope:valide_sultan
		}

		scope:valide_sultan = {
			add_dip = 4
		}

		scope:target_ruler = {
			add_character_modifier = { modifier = forlorn years = 5 mode = add_and_extend }
		}

		add_stability = stability_weak_bonus
	}
}
```