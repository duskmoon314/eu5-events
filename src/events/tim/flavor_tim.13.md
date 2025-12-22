## flavor_tim.13 帖木儿帝国的法律抉择

**时间范围**：1410.1.1 - 1500.1.1（每月 2% 概率触发）

**触发条件**：
- 国家为帖木儿帝国（`tag = TIM`）。
- 已启用政策：蒙古法（`has_policy = mongol_law_policy`）。
- 国家宗教属于穆斯林宗教组（`religion.group = religion_group:muslim`）。

**关键效果**：
- **选项 A** (`flavor_tim.13.a`)：
  - 添加政策：伊斯兰教法（`add_policy = policy:sharia_law_policy`）。
  - 为教士阶层增加大量满意度（`add_estate_satisfaction`：`estate_type:clergy_estate`，`estate_satisfaction_extreme_bonus`）。
- **选项 B** (`flavor_tim.13.b`)：
  - 增加少量陆军传统（`add_army_tradition = army_tradition_mild_bonus`）。
  - 为贵族阶层增加少量满意度（`add_estate_satisfaction`：`estate_type:nobles_estate`，`estate_satisfaction_mild_bonus`）。

**背景介绍**：
帖木儿帝国在15世纪面临着重要的法律与统治体系抉择。作为由蒙古传统军事贵族建立，并统治着广大穆斯林人口的帝国，其统治者需要在延续蒙古的部落军事法律（“蒙古法”）与采纳更符合其主体臣民信仰的伊斯兰教法（“沙里亚法”）之间做出选择。这一抉择不仅关乎法律体系，更深刻影响着帝国与掌握宗教解释权的教士阶层、以及维系军事力量的贵族阶层之间的关系，是决定帝国统治根基与未来走向的关键事件。

**完整事件代码**：
```pdx
flavor_tim.13 = {
	type = country_event
	title = flavor_tim.13.title
	desc = flavor_tim.13.desc
	historical_info = flavor_tim.13.historical_info

	dynamic_historical_event = {
		tag = TIM
		from = 1410.1.1
		to = 1500.1.1
		monthly_chance = 2
	}
	fire_only_once = yes

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		has_policy = mongol_law_policy
		religion.group = religion_group:muslim
	}

	option = {
		name = flavor_tim.13.a

		add_policy = policy:sharia_law_policy

		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_extreme_bonus
		}

	}

	option = {
		name = flavor_tim.13.b

		add_army_tradition = army_tradition_mild_bonus

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}
}
```