## [flavor_chi.2012] 麒麟与长颈鹿

### 时间范围
- **事件窗口**：无明确 `from` 与 `to` 日期限制（代码中未指定，通常由触发条件控制）
- **触发概率**：无 `monthly_chance` 设置（通常由其他机制或前置事件触发）

### 触发条件
- **主要触发**：代码中未直接定义 `trigger` 字段，通常由前置事件或特定游戏状态（如完成中国探险任务链）触发。
- **隐含条件**：事件通过 `set_chinese_expedition_scopes = yes` 设置中国探险相关作用域，暗示其属于中国探险事件序列的一部分。

### 关键效果
**选项 A：`flavor_chi.2012.a`**
- 获得巨额威望加成（`prestige_extreme_bonus`）
- 为国家添加持续 **5 年** 的修正 `chi_giraffe_qilin`（麒麟与长颈鹿）

**选项 B：`flavor_chi.2012.b`**
- 获得巨额威望加成（`prestige_extreme_bonus`）
- 为国家添加持续 **5 年** 的修正 `chi_giraffe`（长颈鹿）

**后续发展**
- 无论选择哪个选项，事件结束后均会触发 `fire_post_expedition_events = yes`，引发后续探险相关事件。

### 背景介绍
在明朝的郑和远航或后续的探险活动中，船队从海外带回了珍奇异兽。其中，长颈鹿因其奇特的外形被朝廷视为祥瑞，甚至可能与神话中的“麒麟”相联系。朝廷如何对待和诠释这些外来贡品，不仅关乎皇室威望，也可能影响朝廷对海外探索的态度与政策。

### 完整事件代码
```pdx
flavor_chi.2012 = {
	type = country_event
	title = flavor_chi.2012.title
	desc = flavor_chi.2012.desc

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_chinese_expedition_scopes = yes
	}

	illustration_tags = {
        10 = happy
        10 = interior
    }

	option = {
		name = flavor_chi.2012.a
		
		add_prestige = prestige_extreme_bonus
		add_country_modifier = {
			mode = add
			modifier = chi_giraffe_qilin
			years = 5
		}
	}

	option = {
		name = flavor_chi.2012.b
		
		add_prestige = prestige_extreme_bonus
		add_country_modifier = {
			mode = add
			modifier = chi_giraffe
			years = 5
		}
	}

	after = {
		fire_post_expedition_events = yes
	}
}
```