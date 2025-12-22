## [flavor_nov.105] 乌什库尼克海盗的解散

**时间范围**：1480.1.1 - 1580.1.1，每月 6% 概率触发

**触发条件**：
- 国家拥有统治者。
- 国家已拥有 `ushkuiniks` 改革。
- 当前时代为文艺复兴时代或大发现时代。
- 国家未处于战争状态。

**关键效果**：
- **选项 A：我们别无选择，只能接受并解散海盗组织**
  - 为国家添加名为 `nov_ushkuiniks_dissolved` 的修正，持续 100 年。
  - 显示自定义提示 `ushkuiniks_greatly_weakened_tt`。
  - 获得少量威望惩罚。
  - 获得大量稳定度加成。
- **选项 B：我们绝不屈服！**
  - 获得大量威望加成。
  - 获得大量稳定度惩罚。

**背景介绍**：
乌什库尼克是活跃于诺夫哥罗德共和国的一群河盗和探险者，他们沿伏尔加河等水道进行劫掠和贸易，是诺夫哥罗德早期扩张的重要力量。随着中央集权的加强和贸易路线的规范化，这些半独立的武装团伙逐渐成为国家治理的隐患。此事件反映了诺夫哥罗德在文艺复兴与大发现时代背景下，面临整合内部力量、规范社会秩序的选择：是顺应趋势解散这些组织以换取稳定，还是坚持传统并承受其带来的动荡。

**完整事件代码**：
```plaintext
flavor_nov.105 = { # Dismantling of the Ushkuyniks
	type = country_event
	title = flavor_nov.105.title
	desc = flavor_nov.105.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = NOV
		from = 1480.1.1
		to = 1580.1.1
		monthly_chance = 6
	}


	trigger = {
		has_ruler = yes
		has_advance = ushkuiniks
		OR = {
			current_age = age_2_renaissance
			current_age = age_3_discovery
		}
		at_war = no
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = our_ruler
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}


	option = { # We have no choice but to accept, dismantle the pirate organization
		name = flavor_nov.105.a
		add_country_modifier = { modifier = nov_ushkuiniks_dissolved years = 100 mode = add }
		custom_tooltip = ushkuiniks_greatly_weakened_tt
		add_prestige = prestige_mild_penalty
		add_stability = stability_extreme_bonus
		
	}
	option = { # We will never give in!
		name = flavor_nov.105.b
		add_prestige = prestige_severe_bonus
		add_stability = stability_extreme_penalty
	}
}
```