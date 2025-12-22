## [flavor_bra_dynasty.1100] 维特尔斯巴赫王朝的混乱与帝国反应

**时间范围**：1300.1.1 - 1800.1.1（每月 100% 概率）

**触发条件**：
- 国家拥有统治者。
- 满足 `bra_has_dynastic_chaos_active_trigger` 条件（布拉班特王朝混乱状态激活）。
- 变量 `bra_wittelsbacher_investment_var` 的值小于或等于 -20。
- 该国不是神圣罗马帝国皇帝。
- 该国不是附庸国。
- 神圣罗马帝国（国际组织）存在。
- 神圣罗马帝国拥有领导者（皇帝），且该领导者国家：
  - 与触发国不在共主邦联中。
  - 与触发国没有王室联姻。
  - 其统治者没有配偶是触发国的统治者。

**关键效果**：
- **选项 A**：选择此选项后，将立即（7天后）非静默地触发事件 `flavor_bra_dynasty.1101`，目标对象为神圣罗马帝国的皇帝国家。

**背景介绍**：
此事件模拟了布拉班特公国在维特尔斯巴赫王朝统治下陷入严重内部混乱与继承危机时，与神圣罗马帝国中央权威（皇帝）之间的紧张关系。当公国内部对维特尔斯巴赫家族的支持跌至谷底，且公国自身并非皇帝、也非帝国其他强权的姻亲或联合统治对象时，其动荡的政局必然会引起帝国皇帝的关注。皇帝很可能将布拉班特的不稳定视为对帝国法律与秩序的挑战，或是一个进行干预、施加影响的契机。

**完整事件代码**：
```plaintext
flavor_bra_dynasty.1100 = {
	type = country_event
	title = flavor_bra_dynasty.1100.title
	image = "gfx/interface/illustrations/international_organization_types/hre.dds"

	illustration_tags = {
		10 = exterior
		10 = armed
	}
	desc = flavor_bra_dynasty.1100.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		from = 1300.1.1
		to = 1800.1.1
		monthly_chance = 100
	}
	trigger = {
		has_ruler = yes
		bra_has_dynastic_chaos_active_trigger = yes
		var:bra_wittelsbacher_investment_var <= -20
		is_emperor = no
		is_subject = no
		exists = international_organization:hre
		international_organization:hre = {
			international_organization_has_leader = yes
			leader_country ?= {
				NOT = { in_union_with = root }
				NOT = { has_royal_marriage_with = root }
				ruler ?= {
					NOT = {
						any_spouse = {
							is_ruler_of = root
						}
					}
				}
			}
		}
	}
	immediate = {
		bra_set_localization_scopes = yes
		international_organization:hre = {
			leader_country ?= {
				save_scope_as = emperor_country
			}
		}
	}
	#The Emperor will be quite disgruntled...
	option = {
		name = flavor_bra_dynasty.1100.a
		scope:emperor_country = {
			trigger_event_non_silently = { id = flavor_bra_dynasty.1101 days = 7 }
		}
	}
}
```