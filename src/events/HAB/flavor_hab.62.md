## flavor_hab.62 皇帝皇冠

**时间范围**：1600.1.1 - 1650.1.1（每月 10% 概率）

**触发条件**：
- 国家政体为君主制 (`government_type = government_type:monarchy`)
- 拥有统治者 (`has_ruler = yes`)
- 统治者的总能力值大于等于 180 (`ruler ?= { total_abilities >= 180 }`)
- 拥有维也纳地区 (`owns = location:vienna`)
- 是神圣罗马帝国的领导者 (`is_leader_of_international_organization = international_organization:hre`)

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_hab.62.a`
  - 花费 6 个月国库收入 (`change_gold_effect = { scale = -6 }`)
  - 获得大量威望 (`add_prestige = prestige_severe_bonus`)
  - 获得大量正统性 (`add_legitimacy = legitimacy_severe_bonus`)
  - 在维也纳地区创建一件名为“kaiserkrone”的皇权类艺术品，品质为 85 (`location:vienna = { create_art = { quality = 85 type = work_of_art_type:regalia key = kaiserkrone } }`)

- **选项 B**：
  - 名称：`flavor_hab.62.b`
  - 损失大量威望 (`add_prestige = prestige_severe_penalty`)
  - 损失大量正统性 (`add_legitimacy = legitimacy_severe_penalty`)
  - （隐藏效果）销毁名为“kaiserkrone”的艺术品 (`hidden_effect = { destroy_art = work_of_art:kaiserkrone }`)

**背景介绍**：
此事件模拟了神圣罗马帝国皇帝在17世纪早期，为彰显其权威与帝国统治的合法性，在首都维也纳委托制作一顶象征皇权的皇冠（皇帝皇冠）的历史情境。制作皇冠是一项耗资巨大的工程，但能极大地提升皇帝本人的威望和统治的正统性。反之，拒绝或放弃这一象征物，则会被视为对皇权的轻视，导致声望和合法性的严重受损。

**完整事件代码**：
```pdx
flavor_hab.62 = { #Kaiserkrone
	type = country_event
	title = flavor_hab.62.title
	desc = flavor_hab.62.desc

	fire_only_once = yes

	historical_info = flavor_hab.62.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1600.1.1
		to = 1650.1.1
		monthly_chance = 10
	}

	immediate = {
		ruler = {
			save_scope_as = target_ruler
		}
	}

	trigger = {
		government_type = government_type:monarchy
		has_ruler = yes
		ruler ?= { total_abilities >= 180 }
		owns = location:vienna
		is_leader_of_international_organization = international_organization:hre
	}

	option = {
		name = flavor_hab.62.a
		historical_option = yes
		change_gold_effect = { scale = -6 }
		add_prestige = prestige_severe_bonus
		add_legitimacy = legitimacy_severe_bonus
		location:vienna = {
			create_art = {
				quality = 85
				type = work_of_art_type:regalia
				key = kaiserkrone
			}
		}
	}

	option = {
		name = flavor_hab.62.b
		add_prestige = prestige_severe_penalty
		add_legitimacy = legitimacy_severe_penalty
		hidden_effect = {
			destroy_art = work_of_art:kaiserkrone
		}
	}
}
```