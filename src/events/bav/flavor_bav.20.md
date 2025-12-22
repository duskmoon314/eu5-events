## flavor_bav.20 巴伐利亚法典编纂

### 时间范围
**1400.1.1 - 1550.1.1**，每月 **3%** 概率触发。

### 触发条件
- 国家拥有君主。
- 国家稳定度不低于 **20**。
- 当前君主行政能力不低于 **60**。

### 关键效果
**选项 A：`flavor_bav.20.a`**
- 稳定度：轻微惩罚。
- 贵族阶层满意度：严重惩罚。
- 社会价值观：向“去中心化”方向移动。
- 解锁并启用政策 **`bav_codex_bavarica`**。
- 威望：轻微增益。

**选项 B：`flavor_bav.20.b`**
- 贵族阶层满意度：轻微增益。
- 稳定度：轻微增益。

### 背景介绍
在15至16世纪，巴伐利亚公国面临着加强中央集权与维持传统贵族特权之间的深刻矛盾。编纂一部统一的法律典籍（如《巴伐利亚法典》）成为统治者试图整合法律体系、强化王权的重要举措，但这一过程必然触及地方贵族和等级会议的利益，引发政治博弈。

### 完整事件代码
```pdx
flavor_bav.20 = {
    type = country_event
    title = flavor_bav.20.title
    desc = flavor_bav.20.desc

    fire_only_once = yes
    dynamic_historical_event = {
        tag = BAV
        from = 1400.1.1
        to = 1550.1.1
        monthly_chance = 3
    }

    illustration_tags = {
        10 = regular
        10 = interior
    }

    trigger = {
        has_ruler = yes
        stability >= 20
        ruler = { adm >= 60 }
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		save_scope_as = target_country
		ruler ?= {
			save_scope_as = target_ruler
		}
		previous_ruler ?= {
			save_scope_as = previous_ruler
		}
	}

    option = {
        name = flavor_bav.20.a
		add_stability = stability_mild_penalty
        add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		unlock_policy_effect = { type = bav_codex_bavarica }
		add_policy = policy:bav_codex_bavarica
        add_prestige = prestige_mild_bonus
    }

    option = {
        name = flavor_bav.20.b
        add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
 		add_stability = stability_mild_bonus
   }
}
```