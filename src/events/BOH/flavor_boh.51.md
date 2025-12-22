## flavor_boh.51 波希米亚酿酒传统

**时间范围**：1350.1.1 - 1836.1.1，每月 1% 概率触发

**触发条件**：
- 国家为波希米亚（BOH）。
- 拥有至少20个省份。
- 在上述省份中，至少有一个省份拥有以下任意一种建筑：
  - 酿酒厂（brewery）
  - 啤酒作坊（beer_workshop）
  - 酿酒磨坊（brewery_mill）
  - 酿酒工场（brewery_manufactory）

**关键效果**：
- **选项**：`flavor_boh.51.a`
  - 增加少量稳定度（`add_stability = stability_mild_bonus`）。
  - 自定义提示文本：`flavor_boh.51.a.tt`。
  - 隐藏效果：所有拥有上述任意一种酿酒建筑的省份，都将获得一次显著的繁荣度提升（`change_prosperity = prosperity_severe_bonus`）。

**背景介绍**：
波希米亚地区拥有悠久的酿酒历史，其啤酒酿造传统可以追溯到中世纪早期。该事件反映了波希米亚王国（或其后继国家）在1350年至1836年间，当国内酿酒业发展到一定规模（拥有大量相关建筑）时，酿酒业对王国经济和社会稳定产生的积极影响。繁荣的酿酒业不仅带来了直接的经济收益，也通过增加就业和贸易促进了地区的整体繁荣。

**完整事件代码**：
```plaintext
flavor_boh.51 = { # Bohemian Brewing Traditions
	type = country_event
	title = flavor_boh.51.title
	desc = flavor_boh.51.desc

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_beer.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BOH
		from = 1350.1.1
		to = 1836.1.1
		monthly_chance = 1
	}

	trigger = {
		any_owned_location = {
			count >= 20
			OR = {
				has_building = building_type:brewery
				has_building = building_type:beer_workshop
				has_building = building_type:brewery_mill
				has_building = building_type:brewery_manufactory
			}
		}
	}

	option = {
		name = flavor_boh.51.a
		add_stability = stability_mild_bonus
		custom_tooltip = flavor_boh.51.a.tt
		hidden_effect = {
			every_owned_location = {
				if = {
					limit = {
						OR = {
							has_building = building_type:brewery
							has_building = building_type:beer_workshop
							has_building = building_type:brewery_mill
							has_building = building_type:brewery_manufactory
						}
					}
					change_prosperity = prosperity_severe_bonus
				}
			}
		}
	}
}
```