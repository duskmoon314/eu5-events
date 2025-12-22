## [flavor_vij.4] 维查耶纳加尔宗教事务

### 时间范围
**1530.1.1 - 1580.1.1**
-   触发概率：每月 2% 概率

### 触发条件
-   国家 **没有** 摄政王 (`has_regent = no`)。
-   国家 **拥有** 彭纳孔达地区 (`owns = location:penukonda`)。

### 关键效果
**选项 A：`flavor_vij.4.a`**
-   **历史选项** (`historical_option = yes`)
-   国库资金减少 (`change_gold_effect = { scale = -2 }`)。
-   **条件效果**：如果国家是 **印度教分支国际组织** (`international_organization_type:hindu_branch`) 的成员，且该组织当前政策为 **湿婆派** (`policy:shaivism`)，则获得 **轻度自控力加成** (`add_self_control = self_control_mild_bonus`)。
-   获得 **巨额威望加成** (`add_prestige = prestige_severe_bonus`)。

**选项 B：`flavor_vij.4.b`**
-   获得 **轻度威望惩罚** (`add_prestige = prestige_mild_penalty`)。

### 背景介绍
此事件反映了16世纪维查耶纳加尔帝国在宗教事务上面临的抉择。帝国以印度教为主要信仰，内部存在不同的教派（如湿婆派）。统治者需要在维护宗教传统、满足特定教派诉求与承担相关财政成本之间做出平衡。事件的发生与帝国对彭纳孔达地区的控制密切相关，该地区是帝国后期的重要中心之一。

### 完整事件代码
```pdx
flavor_vij.4 = {
	type = country_event
	title = flavor_vij.4.title
	desc = flavor_vij.4.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VIJ
		from = 1530.1.1
		to = 1580.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:clergy background = pop_type:clergy }
	}

	trigger = {
		has_regent = no
		owns = location:penukonda
	}

	option = {
		name = flavor_vij.4.a
		historical_option = yes
		change_gold_effect = { scale = -2 }
		if = {
			limit = {
				any_international_organizations_member_of = {
					international_organization_type = international_organization_type:hindu_branch
					international_organization_has_policy = policy:shaivism
				}
			}
			add_self_control = self_control_mild_bonus
		}
		add_prestige = prestige_severe_bonus
	}
	option = {
		name = flavor_vij.4.b
		add_prestige = prestige_mild_penalty
	}
}
```