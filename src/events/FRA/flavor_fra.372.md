## [flavor_fra.372] 弗朗索瓦·马丁·德·维特雷的航行

### 时间范围
**1600.1.1 - 1635.1.1**
- **触发概率**：每月 20% 概率

### 触发条件
事件仅在满足以下所有条件时可能发生：
- 国家拥有统治者。
- 国家未处于战争状态。
- 国家拥有变量 `enable_fra_colonial_ambitions`。
- 国家黄金储备大于 300。
- 国家拥有巴黎地区。

### 关键效果
事件触发后，会立即创建一位名为弗朗索瓦·马丁·德·维特雷的新角色，其属性如下：
- 行政能力：65
- 外交能力：57
- 军事能力：43
- 出生于 1575.1.13，地点为巴黎。
- 文化：法兰西文化
- 宗教：天主教
- 阶层：农民阶层
- 艺术家技能：0.60
- 艺术家类型：作家

随后，玩家需从以下两个选项中选择其一：

**选项 A：委托他撰写旅行见闻录！**
- **历史选项**：是
- **效果**：
  - 国库黄金减少 250。
  - 国家文化获得“温和的文化影响力加成”。
  - 国家获得“极大的威望加成”。
  - 在巴黎地区创建一件艺术品：
    - 艺术家：弗朗索瓦·马丁·德·维特雷
    - 品质：90
    - 类型：小说
    - 关键标识：`voyage_accounts_of_francois_de_vitre`
  - 将角色弗朗索瓦·马丁·德·维特雷移动至法兰西国家。
  - 设置变量 `fra_eoc_inspiration` 的值为 1（可能为后续事件“法兰西统治者可能获得灵感”埋下伏笔）。
  - **AI 选择概率**：75%

**选项 B：他的旅行故事真是引人入胜！**
- **效果**：
  - 国家获得“温和的威望加成”。
  - **隐藏效果**：角色弗朗索瓦·马丁·德·维特雷被静默移除（死亡）。
  - **AI 选择概率**：25%

### 背景介绍
此事件反映了17世纪初法兰西王国在和平时期，具备一定经济实力和殖民野心背景下，对海外探索与知识传播的关注。弗朗索瓦·马丁·德·维特雷作为一位虚构的旅行家与作家，其“航行”象征着法国对亚洲贸易路线与异域文化的兴趣。事件的核心抉择在于：是投入资源支持他将见闻系统化、艺术化地记录下来，以提升国家文化与声望；还是仅将其故事作为宫廷趣谈，放弃进一步的投资与潜在的长远文化影响。这体现了早期近代国家在文化赞助、知识积累与财政支出之间的权衡。

### 完整事件代码
```txt
flavor_fra.372 = { # The Voyage of François Martin de Vitre # Asian Trade
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.372.title
 	desc = flavor_fra.372.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1600.1.1
		to = 1635.1.1
		monthly_chance = 20
	}

 	trigger = {
		has_ruler = yes
		at_war = no
		has_variable = enable_fra_colonial_ambitions
		gold > 300
		owns = location:paris
 	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_francis.name_martin
			last_name = de_vitre
			adm = 65
			dip = 57
			mil = 43
			birth_date = 1575.1.13
			birth_location = location:paris
			culture = culture:french
			religion = religion:catholic
			script = francois_de_vitre
			estate = estate_type:peasants_estate
			artist_skill = 0.60
			artist = writer
			save_scope_as = target_character
			create_in_limbo = yes
		}
		ruler ?= {
            save_scope_as = fra_ruler
        }
	}

 	option = { # Commission him to write an account of his travels!
		name = flavor_fra.372.a
		historical_option = yes
		add_gold = {
			value = -250
		}
		culture = {
			add_cultural_influence = cultural_influence_mild_bonus
		}
		add_prestige = prestige_extreme_bonus
		location:paris = {
			create_art = {
				artist = scope:target_character
				quality = 90
				type = work_of_art_type:novel
				key = voyage_accounts_of_francois_de_vitre
			}
		}
		scope:target_character = {
            move_country = c:FRA
        }
		custom_tooltip = fra_ruler_may_become_inspired_french_eoc
		set_variable = { name = fra_eoc_inspiration value = 1 }
		ai_chance = {
			factor = 0.75
		}
 	}

 	option = { # His tales of his travels are fascinating!
		name = flavor_fra.372.b
		add_prestige = prestige_mild_bonus
		hidden_effect = {
			scope:target_character = {
            	kill_character_silently = scope:target_character
        	}
		}
		ai_chance = {
			factor = 0.25
		}
 	}
}
```