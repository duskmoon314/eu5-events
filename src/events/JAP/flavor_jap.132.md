## flavor_jap.132 九州探题

**时间范围**：1370.1.1 - 1405.1.1（每月 12% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家未处于战争状态。
- 国家拥有变量 `jap_integrating_the_shugo`。
- 国际组织 `japanese_shogunate`（日本幕府）中：
  - 至少有一个成员的文化 **不是** `kyushu_culture`（九州文化）。
  - 至少有一个成员的文化 **是** `kyushu_culture`（九州文化）。

**关键效果**：
- **选项 A：`<clan> 将担任九州探题`**
  - 标记为 **历史选项**。
  - 效果：
    - 增加 `stability_mild_bonus`（少量稳定度）。
    - 对 `non_kyushu_clan_tandai`（非九州文化的大名）：
      - 添加国家修正 `jap_shugo_tandai_of_kyushu`（持续20年）。
      - 增加对日本（`JAP`）的 `jap_tandai_of_kyushu` 好感度修正。
- **选项 B：任命一个当地的九州家族**
  - 效果：
    - 增加 `stability_weak_bonus`（微弱稳定度）。
    - 增加 `legitimacy_mild_bonus`（少量正统性）。
    - 对 `kyushu_clan_tandai`（九州文化的大名）：
      - 添加国家修正 `jap_shugo_tandai_of_kyushu`（持续20年）。
      - 增加对日本（`JAP`）的 `jap_kyushu_tandai` 好感度修正。

**背景介绍**：
在室町幕府早期，为了加强对九州地区的控制并协调当地守护大名的关系，幕府设立了“九州探题”这一职位。此事件模拟了幕府在选择由外地大名还是本地九州大名担任此关键职务时所面临的决策。任命外地大名可能更符合中央集权的意图，而选择本地家族则可能有助于安抚地方势力并获得其支持。

**完整事件代码**：
```pdx
flavor_jap.132 = { # Kyūshū Tandai
	type = country_event
	title = flavor_jap.132.title
	desc = flavor_jap.132.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1370.1.1
		to = 1405.1.1
		monthly_chance = 12
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	trigger = {
		has_ruler = yes
		at_war = no
		has_variable = jap_integrating_the_shugo
		international_organization:japanese_shogunate ?= {
			any_international_organization_member = {
				NOT = { culture = culture:kyushu_culture }
			}
			any_international_organization_member = {
				culture = culture:kyushu_culture
			}
		}
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
		international_organization:japanese_shogunate ?= {
			random_international_organization_member = {
				limit = {
					NOT = { culture = culture:kyushu_culture }
					NOT = { tag = JAP }
					NOT = { tag = STC }
					NOT = { tag = NTC }
					NOT = { tag = YMT }
				}
				save_scope_as = non_kyushu_clan_tandai
			}
			random_international_organization_member = {
				limit = {
					culture = culture:kyushu_culture
					NOT = { tag = JAP }
					NOT = { tag = STC }
					NOT = { tag = NTC }
					NOT = { tag = YMT }
				}
				save_scope_as = kyushu_clan_tandai
			}
		}
	}

	option = { # The <clan> shall serve as the Tandai of Kyushu
		name = flavor_jap.132.a
		historical_option = yes
		add_stability = stability_mild_bonus
		scope:non_kyushu_clan_tandai = {
			add_country_modifier = { modifier = jap_shugo_tandai_of_kyushu years = 20 mode = add }
			add_opinion = { target = c:JAP modifier = jap_tandai_of_kyushu }
		}
	}
	option = { # Appoint a local kyushuan clan instead
		name = flavor_jap.132.b
		add_stability = stability_weak_bonus
		add_legitimacy = legitimacy_mild_bonus
		scope:kyushu_clan_tandai = {
			add_country_modifier = { modifier = jap_shugo_tandai_of_kyushu years = 20 mode = add }
			add_opinion = { target = c:JAP modifier = jap_kyushu_tandai }
		}
	}
}
```