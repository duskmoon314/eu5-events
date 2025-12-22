## flavor_rus.62 亚历山大·拉季舍夫与《从圣彼得堡到莫斯科的旅行》

### 时间范围
**1790年1月1日 - 1840年1月1日**，每月有 **10%** 的概率触发。

### 触发条件
- **人物状态**：角色 `rus_alexander_radishchev` 必须存活，且未被流放。
- **领土控制**：
  - `moscow` 地区必须由玩家国家拥有并控制。
  - `neva` 地区必须由玩家国家拥有并控制。
- **社会或政治条件**（满足其一即可）：
  - 社会价值 `serfdom_vs_free_subjects` 低于 -10。
  - 已实施政府改革 `autocracy`。

### 关键效果
#### 选项 A
- **名称**：`flavor_rus.62.a`
- **历史选项**：是
- **效果**：
  - 为国家添加名为 `exodus_of_artists` 的修正，持续 **25年**，模式为叠加并延长。
  - 政府权力遭受严重惩罚。
  - 显示自定义提示 `flavor_rus.62.tt1`。
- **AI选择概率因子**：1

#### 选项 B
- **名称**：`flavor_rus.62.b`
- **效果**：
  - 在 `moscow` 地区创建一件艺术品：
    - 类型：小说
    - 关键标识：`a_journey_from_st_petersburg_to_moscow`
    - 质量：90
    - 艺术家：亚历山大·拉季舍夫
  - 为亚历山大·拉季舍夫增加 **0.03** 点艺术家技能。
  - 贵族阶层满意度遭受严重惩罚。
  - 显示自定义提示 `flavor_rus.62.tt2`。
- **AI选择概率因子**：0.5

### 背景介绍
该事件反映了18世纪末至19世纪初俄罗斯帝国知识分子的处境。亚历山大·拉季舍夫是一位作家和思想家，他的作品《从圣彼得堡到莫斯科的旅行》尖锐地批判了农奴制和专制统治。事件模拟了沙皇政府面对此类“危险思想”时的抉择：是压制并导致人才外流，还是容忍其创作但激怒维护现有秩序的贵族阶层。

### 完整事件代码
```plaintext
flavor_rus.62 = {
	type = country_event
	title = flavor_rus.62.title
	desc = flavor_rus.62.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1790.1.1
		to = 1840.1.1
		monthly_chance = 10
	}

	trigger = {

		character:rus_alexander_radishchev ?= {
			is_alive = yes
			NOT = {
				has_character_modifier = exiled
			}
		}

		location:moscow = {
			owner = root
			controller = root
		}

		location:neva = {
			owner = root
			controller = root
		}

		OR = {
			societal_value:serfdom_vs_free_subjects < -10
			has_reform = government_reform:autocracy
		}

	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {

		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		character:rus_alexander_radishchev = {
			save_scope_as = alexander_radishchev
		}

		location:moscow = {
			save_scope_as = target_location
		}

	}

	option = {
		name = flavor_rus.62.a
		historical_option = yes

		add_country_modifier = {
			modifier = exodus_of_artists
			years = 25
			mode = add_and_extend
		}

		add_government_power = government_power_severe_penalty

		custom_tooltip = flavor_rus.62.tt1

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_rus.62.b

		location:moscow = {
			create_art = {
				quality = 90
				artist = scope:alexander_radishchev
				type = work_of_art_type:novel
				key = a_journey_from_st_petersburg_to_moscow
			}
		}

		scope:alexander_radishchev = {
			add_artist_skill = 0.03
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}

		custom_tooltip = flavor_rus.62.tt2

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_rus.62.historical_info

}
```