## flavor_eng.132 查尔斯·布兰登登场

### 时间范围
**1500.1.1 - 1530.1.1**（每月 1% 概率触发）

### 触发条件
- 国家拥有统治者。
- 统治者拥有王朝。
- 统治者的王朝为 **兰开斯特王朝** 或 **都铎王朝**。

### 关键效果
**选项 A (历史选项)**
- 人物 **查尔斯·布兰登** 获得：
  - 一个随机的“将军”类别特质。
  - 军事能力 +10。
  - 隐藏效果：添加“拒绝在内阁任职”修正（持续至游戏结束）。
- 显示自定义提示 `flavor_eng.132.tt1` 和 `flavor_eng.132.tt2`。

**选项 B**
- 人物 **查尔斯·布兰登** 获得：
  - 行政能力 +10。
- **贵族阶层** 满意度遭受严重惩罚。
- 显示自定义提示 `flavor_eng.132.tt1`。

**选项 C**
- 国家获得 **少量威望**。
- 隐藏效果：**杀死** 人物查尔斯·布兰登。

### 背景介绍
该事件模拟了查尔斯·布兰登（约1484-1545年）在英格兰历史上的登场。他是第一代萨福克公爵，亨利八世最亲密的朋友和妹夫，在军事和政治上均有重要影响。事件发生的时间窗口（1500-1530年）正值都铎王朝早期，英格兰王权巩固和对外扩张的关键时期。布兰登作为军事指挥官参与了法国战争，并因其与王室的关系在宫廷政治中扮演了复杂角色。事件选项反映了玩家如何利用这位历史人物：是发挥其军事才能（历史路径），还是尝试将其培养为行政官员，抑或直接将其排除在权力核心之外。

### 完整事件代码
```pdx
flavor_eng.132 = {
	type = country_event
	title = flavor_eng.132.title
	desc = flavor_eng.132.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1500.1.1
		to = 1530.1.1
		monthly_chance = 1
	}

	trigger = {
		has_ruler = yes
		ruler = {
			has_dynasty = yes
		}
		OR = {
			ruler.dynasty = dynasty:lancaster_dynasty
			ruler.dynasty = dynasty:tudor_dynasty
		}

	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_charles
			last_name = Brandon
			estate = estate_type:nobles_estate
			adm = 60
			dip = 20
			mil = 60
			birth_date = 1484.1.1
			birth_location = location:lowestoft
			religion = ruler.religion
			save_scope_as = charles_brandon
			script = eng_charles_brandon
		}

	}

	option = {
		name = flavor_eng.132.a
		historical_option = yes

		scope:charles_brandon = {
			add_random_trait_from_category = general
			add_mil = 10
			hidden_effect = {
				add_character_modifier = {
					modifier = refuses_to_serve_in_cabinet
					years = -1
					mode = add_and_extend
				}
			}
		}

		custom_tooltip = flavor_eng.132.tt1
		custom_tooltip = flavor_eng.132.tt2

	}

	option = {
		name = flavor_eng.132.b

		scope:charles_brandon = {
			add_adm = 10
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }

		custom_tooltip = flavor_eng.132.tt1

	}

	option = {
		name = flavor_eng.132.c

		add_prestige = prestige_weak_bonus

		hidden_effect = { kill_character_silently = scope:charles_brandon }

	}

	historical_info = flavor_eng.132.historical_info

}
```