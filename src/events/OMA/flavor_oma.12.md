## flavor_oma.12 阿曼的反海盗政策

**时间范围**：1500.1.1 - 1700.1.1（每月 5% 概率）

**触发条件**：
- 国家标签为 `OMA`（阿曼）。
- 完全控制 `oman_area`（阿曼地区）。
- 已启用 `anti_piracy_policy`（反海盗政策）。

**关键效果**：
- **选项 A** (`flavor_oma.12.a`)：
  - 启用政策 `policy:issue_letter_of_marque_policy`（颁发私掠许可证政策）。
  - 增加水手数量，数值为 `root.monthly_sailors`（国家每月水手收入）的 1 倍。
- **选项 B** (`flavor_oma.12.b`)：
  - 启用政策 `policy:state_piracy_policy`（国家海盗政策）。
  - 社会价值观 `land_vs_naval`（陆军与海军侧重）向右侧（海军侧重）轻微移动。
- **选项 C** (`flavor_oma.12.c`)：
  - 增加 `stability_mild_bonus`（少量稳定度）。

**背景介绍**：
在16至17世纪，阿曼苏丹国凭借其位于阿拉伯半岛东南海岸的战略位置，成为印度洋贸易的重要参与者。随着葡萄牙等欧洲势力的介入和地区海盗活动的加剧，控制阿曼本土并已采取反海盗措施的统治者面临着一个关键抉择：是进一步通过官方授权私掠来打击海盗并增强海军力量，还是索性将海盗活动“国有化”以谋取利益，亦或是采取更为保守的维稳策略。这一事件反映了早期现代印度洋海域权力博弈与海洋政策的复杂性。

**完整事件代码**：
```pdx
flavor_oma.12 = {
	hide_portraits = yes
	type = country_event
	title = flavor_oma.12.title
	desc = flavor_oma.12.desc
	fire_only_once = yes

	dynamic_historical_event = {
		tag = OMA
		from = 1500.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {
		own_entire_area = area:oman_area
		has_policy = anti_piracy_policy
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_oma.12.a

		add_policy = policy:issue_letter_of_marque_policy

		add_sailors = { value = root.monthly_sailors multiply = 1 }
	}

	option = {
		name = flavor_oma.12.b

		add_policy = policy:state_piracy_policy

		change_societal_value = { type = land_vs_naval value = societal_value_tiny_move_to_right }
	}

	option = {
		name = flavor_oma.12.c

		add_stability = stability_mild_bonus
	}
}
```