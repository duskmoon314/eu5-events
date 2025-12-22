## flavor_jap.7 武家诸法度

**时间范围**：1610.1.1 - 1700.1.1（每月 10% 概率触发）

**触发条件**：
- 国家拥有统治者。
- 国际组织 `japanese_shogunate`（日本幕府）存在。
- 当前国家（`root`）是该国际组织的领导者。

**关键效果**：
- **选项 A (历史选项)**：
  - 为国际组织 `japanese_shogunate` 解锁法律 `jap_buke_shohatto`。
  - 为该国际组织添加政策 `jap_buke_shohatto_enforced`。
  - 对国际组织中所有属于日本文化组（`japanese_group`）且非当前国家的成员，静默触发事件 `flavor_jap.8`。
- **选项 B**：
  - 为国际组织 `japanese_shogunate` 解锁法律 `jap_buke_shohatto`。
  - 为该国际组织添加政策 `jap_buke_shohatto_guidelines`。
  - 对国际组织中所有属于日本文化组（`japanese_group`）且非当前国家的成员，静默触发事件 `flavor_jap.8`。
- **选项 C**：
  - 国家获得 `stability_severe_penalty`（严重稳定性惩罚）。

**背景介绍**：
此事件模拟了江户幕府初期颁布《武家诸法度》的历史时刻。该法令由德川幕府制定，旨在规范各地大名的行为，加强中央集权，巩固幕府统治。事件中，作为幕府将军的玩家需要决定如何推行这一关键法令，是严格执行、提供指导方针，还是拒绝颁布并承受国内不稳的后果。

**完整事件代码**：
```pdx
flavor_jap.7 = { #Buke Shohatto
	hide_portraits = yes
	type = country_event
	title = flavor_jap.7.title
	desc = flavor_jap.7.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1610.1.1
		to = 1700.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	trigger = {
		has_ruler = yes
		exists = international_organization:japanese_shogunate
		international_organization:japanese_shogunate.leader_country ?= root
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = { save_scope_as = target_character }
	}

	option = {
		name = flavor_jap.7.a
		historical_option = yes
		international_organization:japanese_shogunate ?= {
			international_organization_unlock_law_effect = { type = jap_buke_shohatto }
			add_policy_to_international_organization = policy:jap_buke_shohatto_enforced
			every_international_organization_member = {
				limit = {
					culture = { has_culture_group = culture_group:japanese_group }
					NOT = { this = root }
				}
				trigger_event_silently = { id = flavor_jap.8 }
			}
		}
	}
	option = {
		name = flavor_jap.7.b
		international_organization:japanese_shogunate ?= {
			international_organization_unlock_law_effect = { type = jap_buke_shohatto }
			add_policy_to_international_organization = policy:jap_buke_shohatto_guidelines
			every_international_organization_member = {
				limit = {
					culture = { has_culture_group = culture_group:japanese_group }
					NOT = { this = root }
				}
				trigger_event_silently = { id = flavor_jap.8 }
			}
		}
	}
	option = {
		name = flavor_jap.7.c
		add_stability = stability_severe_penalty
	}
}
```