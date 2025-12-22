## flavor_tur.139 凯曼克斯的改革

**时间范围**：无明确起止日期（由前置事件 `flavor_tur.21` 触发）
**触发概率**：满足条件后立即触发（无 `monthly_chance` 字段）

### 触发条件
事件触发需同时满足以下所有条件：
1.  **人物状态**：名为 `tur_kemankes` 的角色必须：
    *   存活 (`is_alive = yes`)
    *   拥有 `head_of_the_cabinet_modifier`（内阁首脑）角色修正。
2.  **国家状态**：国家需满足以下任一条件：
    *   拥有政府改革：`ottoman_imperial_harem`（奥斯曼帝国后宫）
    *   拥有国策：`harem_policy`（后宫政策）
    *   拥有国策：`valide_sultan_court_policy`（苏丹皇太后宫廷政策）

### 关键效果
玩家需从以下两个选项中选择其一：

*   **选项 A (flavor_tur.139.a)**
    *   **标记**：历史选项 (`historical_option = yes`)
    *   **效果**：
        1.  **社会价值观调整**：
            *   `land_vs_naval`（陆军 vs 海军）：小幅向左移动（偏向陆军）。
            *   `capital_economy_vs_traditional_economy`（首都经济 vs 传统经济）：大幅向左移动（偏向首都经济）。
            *   `belligerent_vs_conciliatory`（好战 vs 和解）：小幅向左移动（偏向好战）。
            *   `mysticism_vs_jurisprudence`（神秘主义 vs 法学）：微幅向右移动（偏向法学）。
        2.  **军事**：获得 `army_tradition_weak_bonus`（少量陆军传统）。
        3.  **随机事件**：50% 概率为国家添加 `war_at_court`（宫廷斗争）修正，持续 5 年（若已有此修正则延长持续时间）。

*   **选项 B (flavor_tur.139.b)**
    *   **效果**：获得 `stability_weak_bonus`（少量稳定度）。

### 背景介绍
此事件描绘了奥斯曼帝国历史上，由大维齐尔凯曼克斯·卡拉·穆斯塔法帕夏主导的一系列改革尝试。在帝国后宫政治（哈雷姆）影响力巨大的背景下，作为内阁首脑的凯曼克斯试图推行改革，以加强中央集权、整顿经济和军事。然而，这些改革措施往往触及传统势力与宫廷内既得利益集团，可能引发激烈的内部斗争。选项A代表了历史上凯曼克斯推行其激进改革计划的路径，虽能强化国家机器，但也伴随着引发宫廷内耗的风险；选项B则代表了一种更为保守、寻求稳定的妥协方案。

### 事件代码
```pdx
flavor_tur.139 = { #The Reforms of Kemankes, triggered by flavor_tur.21
	type = country_event
	title = flavor_tur.139.title
	desc = flavor_tur.139.desc

	historical_info = flavor_tur.139.historical_info

	trigger = {

		character:tur_kemankes = {
  			is_alive = yes
  			has_character_modifier = head_of_the_cabinet_modifier
   		}

   		OR = {
 			has_reform = government_reform:ottoman_imperial_harem
 			has_policy = harem_policy
 			has_policy = valide_sultan_court_policy
 		}
	}

	option = {
		name = flavor_tur.139.a
		historical_option = yes

		change_societal_value = { type = land_vs_naval value = societal_value_minor_move_to_left }

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_large_move_to_left }

		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_minor_move_to_left }

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }

		add_army_tradition = army_tradition_weak_bonus

		random = {
			chance = 50
			add_country_modifier = { modifier = war_at_court years = 5 mode = add_and_extend }
		}
	}

	option = {
		name = flavor_tur.139.b

		add_stability = stability_weak_bonus
	}
}
```