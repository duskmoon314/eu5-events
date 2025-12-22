## [flavor_mlo.49] 反斯卡利杰里联盟

### 时间范围
- 事件触发时间范围：未指定具体 `from` 和 `to` 日期。
- 触发概率：未指定 `monthly_chance`。

### 触发条件
- 国家 `c:VER`（维罗纳）必须存在。

### 关键效果
**选项 A：flavor_mlo.49.a**
- **历史选项**：是
- 对 `c:VER`（维罗纳）获得一个持续 **15 年** 的宣战理由，类型为 `casus_belli:cb_cut_down_in_size`。
- 获得国家修正 `war_against_verona_modifier`，持续时间为 `modifier_duration_years_very_short`（替换模式）。
- 在 `c:VER`（维罗纳）的首都施加 `antagonism_anti_scaligeri_league` 的对抗性影响。
- 与 `c:VER`（维罗纳）互相获得 `opinion_anti_scaligeri_league` 的外交关系修正。
- 获得 `army_tradition_extreme_bonus` 的陆军传统。
- 自定义提示：我们将在接下来一年内自动加入即将到来的战争。

**选项 B：flavor_mlo.49.b**
- 获得 `legitimacy_extreme_penalty` 的合法性惩罚。

### 背景介绍
此事件围绕中世纪意大利北部维罗纳的斯卡利杰里家族展开。斯卡利杰里家族是维罗纳的统治者，以其强权政治和军事扩张闻名。事件模拟了周边势力或内部反对派可能联合起来，形成“反斯卡利杰里联盟”，旨在遏制或削弱维罗纳的势力。选择支持联盟将导致与维罗纳的紧张关系升级甚至战争，而拒绝联盟则可能在国内引发合法性危机。

### 完整事件代码
```plaintext
flavor_mlo.49 = {
	type = country_event
	title = flavor_mlo.49.title
	desc = flavor_mlo.49.desc
	historical_info = flavor_mlo.49.historical_info

	trigger = {
		country_exists = c:VER
	}

	illustration_tags = {
		10 = armed
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mlo.49.a

		historical_option = yes

		ai_will_select = { value = 1 }

		add_casus_belli = {
			target = c:VER
			type = casus_belli:cb_cut_down_in_size
			years = 15
		}

		add_country_modifier = {
			modifier = war_against_verona_modifier
			years = modifier_duration_years_very_short
			mode = replace
		}

		c:VER = {
			drop_antagonism_bomb = {
				target = c:VER.capital
				modifier = antagonism_anti_scaligeri_league
			}
		}

		add_opinion_mutual_effect = {
			target = c:VER
			modifier = opinion_anti_scaligeri_league
		}

		add_army_tradition = army_tradition_extreme_bonus

		custom_tooltip = should_we_accept_we_will_automatically_join_the_upcoming_war_within_next_year_tt
	}

	option = {
		name = flavor_mlo.49.b

		ai_will_select = { value = 0 }

		add_legitimacy = legitimacy_extreme_penalty
	}
}
```