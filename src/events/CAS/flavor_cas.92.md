## flavor_cas.92 佩德罗·卡尔德隆·德·拉·巴尔卡登场

**时间范围**：1645.1.1 - 1665.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有马德里地区。
- 首都拥有剧院建筑。

**关键效果**：
- **选项 A (历史选项)**：
  - 花费 5 点规模的金币。
  - 使新创建的人物（佩德罗·卡尔德隆·德·拉·巴尔卡）加入我国，并为其添加“杰出人物”特质。
  - 获得大量威望。
- **选项 B**：
  - 损失大量威望。
  - （隐藏效果）无声地杀死新创建的人物。

**背景介绍**：
此事件模拟了西班牙黄金时代著名剧作家、诗人佩德罗·卡尔德隆·德·拉·巴尔卡在宫廷中崭露头角的历史时刻。卡尔德隆以其深刻的宗教剧和哲学戏剧闻名，是继洛佩·德·维加之后西班牙文学史上最重要的人物之一。事件要求首都马德里拥有剧院，反映了文化艺术发展对宫廷赞助的依赖。玩家可以选择赞助这位艺术家以提升国家文化声望，或选择忽视其才华。

**完整事件代码**：
```pdx
flavor_cas.92 = { #Pedro Calderón de la Barca
	type = country_event
	title = flavor_cas.92.title
	desc = flavor_cas.92.desc
	
	fire_only_once = yes

	historical_info = flavor_cas.92.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1645.1.1
		to = 1665.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:madrid
		capital = {
			has_building = building_type:theater
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		create_character = {
			first_name = name_peter
			dynasty = dynasty:calderon_barca_dynasty
			birth_date = 1600.1.17
			birth_location = location:madrid
			estate = estate_type:nobles_estate
			artist_skill = { 0.9 1 }
			culture = culture:castilian
			save_scope_as = target_character
			create_in_limbo = yes
			artist = composer
		}
	}

	option = {
		name = flavor_cas.92.a
		historical_option = yes
		change_gold_effect = { scale = -5 }
		scope:target_character = {
			move_country = root
			add_trait = trait:prominent
		}
		add_prestige = prestige_severe_bonus
	}

	option = {
		name = flavor_cas.92.b
		add_prestige = prestige_severe_penalty
		hidden_effect = {
			kill_character_silently = scope:target_character
		}
	}
}
```