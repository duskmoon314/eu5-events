## [flavor_jap.122] 管领理事会：畠山或细川氏就任

**时间范围**：1365.1.1 - 1405.1.1（每月 60% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家拥有变量 `jap_recently_won_against_shiba`。
- 国家未处于战争状态。
- 国家 `HTK`（畠山氏）存在。
- 国家 `HSK`（细川氏）存在。
- 国际组织 `japanese_shogunate`（日本幕府）中，存在至少一个满足以下条件的成员：
  - 不是附属国。
  - 不是 `HTK`。
  - 不是 `HSK`。
  - 不是 `SBA`（斯波氏）。
  - 未与事件触发国（`root`）处于战争状态。
  - 未与事件触发国（`root`）处于停战状态。

**关键效果**：
- **选项 A（历史选项）**：`<scope> 氏族将暂时领导`
  - 获得 `stability_mild_bonus`（少量稳定度加成）。
  - 被选中的管领领袖（`chosen_kanrei_leader`，随机为 `HTK` 或 `HSK`）获得 `prestige_severe_bonus`（大量威望加成）以及持续30年的国家修正 `jap_new_kanrei_leader`。
- **选项 B**：`将斯波氏从管领理事会中移除，并任命一个新的替代氏族`
  - 获得 `legitimacy_mild_penalty`（少量正统性惩罚）。
  - 新任主要管领成员（`new_major_kanrei_member`）获得 `prestige_extreme_bonus`（巨额威望加成）以及持续30年的国家修正 `jap_senior_kanrei_clan_member` 和 `jap_new_kanrei_leader`，并设置变量 `jap_founding_kanrei_member` 持续175年。
  - `HSK`（细川氏）对 `JAP`（日本）的观感略微下降（`opinion_mildly_displeased`）。
  - `HTK`（畠山氏）对 `JAP`（日本）的观感略微下降（`opinion_mildly_displeased`）。
- **事件后效果**：设置变量 `jap_growth_of_punitive_actions` 持续20年。

**背景介绍**：
此事件模拟了日本室町幕府早期，在击败斯波氏后，管领（Kanrei，幕府最高行政官职）理事会的人事变动。管领作为辅佐将军处理政务的核心职位，其人选在有力守护大名（如畠山氏、细川氏）之间争夺激烈。事件反映了幕府试图在主要军事家族之间平衡权力，或借机调整权力结构以巩固自身权威的政治局面。

**完整事件代码**：
```pdx
flavor_jap.122 = { # Hatakeyama or Hosokawa assumes Kanrei council
	hide_portraits = yes
	type = country_event
	title = flavor_jap.122.title
	desc = flavor_jap.122.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1365.1.1
		to = 1405.1.1
		monthly_chance = 60 # A dynmamic aftermath event time wise
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		has_ruler = yes
		has_variable = jap_recently_won_against_shiba
		at_war = no
		country_exists = c:HTK
		country_exists = c:HSK
		international_organization:japanese_shogunate ?= {
			any_international_organization_member = { # For jap_new_major_kanrei_member
				is_subject = no
				NOT = { tag = HTK }
				NOT = { tag = HSK }
				NOT = { tag = SBA }
				NOT = { is_at_war_with = root }
				NOT = { has_truce_with = root }
			}
		}
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
		random_list = {
			50 = { c:HTK ?={ save_scope_as = chosen_kanrei_leader } }
			50 = { c:HSK ?={ save_scope_as = chosen_kanrei_leader } }
		}
		international_organization:japanese_shogunate ?= {
			random_international_organization_member = {
				limit = {
					is_subject = no
					this != scope:chosen_kanrei_leader
					NOT = { tag = HTK }
					NOT = { tag = HSK }
					NOT = { tag = SBA }
					NOT = { is_at_war_with = root }
					NOT = { has_truce_with = root }
				}
				save_scope_as = new_major_kanrei_member
			}
		}
		c:SBA = {
			remove_variable = jap_founding_kanrei_member
		}
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = { # <scope> clan shall lead for now
		name = flavor_jap.122.a
		historical_option = yes
		add_stability = stability_mild_bonus
		scope:chosen_kanrei_leader = {
			add_prestige = prestige_severe_bonus
			add_country_modifier = { modifier = jap_new_kanrei_leader years = 30 mode = add }
		}
	}
	option = { # Remove Shiba from the Kanrei council, and appoint a new replacement clan
		name = flavor_jap.122.b
		add_legitimacy = legitimacy_mild_penalty
		scope:new_major_kanrei_member = {
			add_prestige = prestige_extreme_bonus
			add_country_modifier = { modifier = jap_senior_kanrei_clan_member years = 30 mode = add }
			add_country_modifier = { modifier = jap_new_kanrei_leader years = 30 mode = add }
			set_variable = { name = jap_founding_kanrei_member years = 175 }
		}
		c:HSK ?= {
			add_opinion = { target = c:JAP modifier = opinion_mildly_displeased }
		}
		c:HTK ?= {
			add_opinion = { target = c:JAP modifier = opinion_mildly_displeased }
		}
	}

	after = {
		set_variable = { name = jap_growth_of_punitive_actions years = 20 }
	}
}
```