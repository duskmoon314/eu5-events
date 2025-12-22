## flavor_nap.10 自然魔法

**时间范围**：1558.1.1 - 1565.1.1，每月 25% 概率触发

**触发条件**：
- 角色 `nap_giambattista_della_porta` 属于当前国家且存活。

**关键效果**：
- **历史选项**：选择此选项将获得少量研究进度加成，并在首都创建一件艺术品。
  - 艺术品类型：专著
  - 艺术家：`nap_giambattista_della_porta`
  - 品质：60 至 70
  - 关键标识：`magia_naturalis`

**背景介绍**：
此事件反映了文艺复兴时期那不勒斯学者吉安巴蒂斯塔·德拉·波尔塔的活动。他在1558年至1565年间撰写并出版了《自然魔法》一书，这是一部融合了自然科学、光学、密码学和神秘学的综合性著作，体现了当时知识探索的跨学科特点，并对欧洲学术圈产生了一定影响。

**完整事件代码**：
```pdx
flavor_nap.10 = { #Magia Naturalis
	type = country_event
	title = flavor_nap.10.title
	desc = flavor_nap.10.desc

	fire_only_once = yes

	image = "gfx/interface/illustrations/institutions/renaissance.dds"

	dynamic_historical_event = {
		tag = NAP
		tag = TWS
		from = 1558.1.1
		to = 1565.1.1
		monthly_chance = 25
	}
	trigger = {
		character:nap_giambattista_della_porta = {
			owner = ROOT
			is_alive = yes
		}
	}

	immediate = {
		character:nap_giambattista_della_porta = { save_scope_as = target_character }
	}

	option = {
		name = flavor_nap.10.a
		historical_option = yes
		add_research_progress = research_progress_mild_bonus

		capital = {
			create_art = {
				artist = scope:target_character
				quality = { 60 70 }
				type = work_of_art_type:treatise
				key = magia_naturalis
			}
		}
	}
}
```