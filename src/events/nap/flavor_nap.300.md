## flavor_nap.300 那不勒斯的未来

**时间范围**：1368.1.1 - 1450.1.1（每月 2% 概率）

**触发条件**：
- 国家为 `NAP`（那不勒斯）。
- 当前统治者满足以下所有条件：
  - 为女性。
  - 在世。
  - 是成年人。
  - 年龄大于40岁。
  - 子嗣数量少于1个。

**关键效果**：
- **选项 A (flavor_nap.300.a)**：
  - 稳定性：轻微惩罚。
  - 正统性：微弱增益。

- **选项 B (flavor_nap.300.b)**：
  - **触发条件**：角色 `nap_maria_anjou_ii` 的配偶存在，且 `nap_maria_anjou_ii` 本人在世并已婚。
  - **效果**：
    - 若国家处于联合统治中，则联合统治的每个国际组织成员将静默触发事件 `flavor_nap.301`。
    - 将新统治者设置为 `nap_maria_anjou_ii` 的配偶。
    - 正统性：轻微惩罚。

- **选项 C (flavor_nap.300.c)**：
  - **触发条件**：省份 `palermo` 的所有者是一个君主制国家且拥有统治者。
  - **效果**：
    - 若国家处于联合统治中，则联合统治的每个国际组织成员将静默触发事件 `flavor_nap.301`。
    - 将新统治者设置为 `palermo` 省份所有者的统治者。
    - 省份 `palermo` 的所有者将静默触发事件 `flavor_nap.2`。
    - 威望：轻微增益。
    - 正统性：极大惩罚。
    - 贵族阶层满意度：轻微惩罚。

- **选项 D (flavor_nap.300.d) (历史选项)**：
  - **触发条件**：国家 `FRA`（法兰西）存在，且其统治者存在，并且 `FRA` 是一个君主制国家。
  - **效果**：
    - 若国家处于联合统治中，则联合统治的每个国际组织成员将静默触发事件 `flavor_nap.301`。
    - 将新统治者设置为 `FRA` 的统治者。
    - 国家 `FRA` 将静默触发事件 `flavor_nap.2`。
    - 威望：轻微增益。
    - 正统性：极大惩罚。
    - 贵族阶层满意度：轻微惩罚。

**背景介绍**：
该事件模拟了14至15世纪那不勒斯王国因女性统治者乔安娜一世（Giovanna I）年老无嗣而引发的继承危机。作为安茹王朝的重要分支，那不勒斯的王位继承问题牵动着周边强国（如法兰西）和国内贵族（如巴勒莫领主）的利益，不同的选择将导向与不同势力的联合统治，深刻影响王国的稳定与未来。

**完整事件代码**：
```pdx
flavor_nap.300 = { #The Future of Naples
	type = country_event

	title = flavor_nap.300.title
	desc = flavor_nap.300.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		from = 1368.1.1
		to = 1450.1.1
		monthly_chance = 2
	}

	trigger = {
		ruler ?= {
			is_female = yes
			is_alive = yes
			is_adult = yes
			age_in_years > 40
			num_of_children < 1
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:nap_robert_i_anjou = {
			save_scope_as = old_king
		}
		location:palermo.owner.ruler = {
			save_scope_as = palermo_ruler
		}
		location:palermo.owner = {
			save_scope_as = palermo_owner
		}
		c:FRA.ruler ?= {
			save_scope_as = french_ruler
		}
		character:nap_maria_anjou_ii.first_spouse ?= {
			save_scope_as = queen_sister_spouse
		}
		character:nap_giovanna_i_anjou  = {
			save_scope_as = queen
		}
	}

	option = {
		name = flavor_nap.300.a
		add_stability = stability_mild_penalty
		add_legitimacy = legitimacy_weak_bonus

	}
	option = {
		name = flavor_nap.300.b
		trigger = {
			exists = scope:queen_sister_spouse
			character:nap_maria_anjou_ii = {
				is_alive = yes
				is_married = yes
			}
		}
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301 }
			}
		}
		set_new_ruler = scope:queen_sister_spouse
		add_legitimacy = legitimacy_mild_penalty
	}
	option = {
		name = flavor_nap.300.c
		trigger = {
			scope:palermo_owner = {
				government_type = government_type:monarchy
				has_ruler = yes
			}
		}
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301}
			}
		}
		set_new_ruler = scope:palermo_ruler
		scope:palermo_owner ={
			trigger_event_silently = { id = flavor_nap.2 }
		}
		add_prestige = prestige_mild_bonus
		add_legitimacy = legitimacy_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
	option = {
		name = flavor_nap.300.d
		historical_option = yes
		trigger = {
			exists = scope:french_ruler
			country_exists = c:FRA
			c:FRA = {
				government_type = government_type:monarchy
				has_ruler = yes
			}
		}
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301 }
			}
		}
		set_new_ruler = c:FRA.ruler
		c:FRA = {
			trigger_event_silently = { id = flavor_nap.2 }
		}
		add_prestige = prestige_mild_bonus
		add_legitimacy = legitimacy_extreme_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
}
```