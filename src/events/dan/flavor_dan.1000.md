## flavor_dan.1000 丹麦-印度特许状

**时间范围**：1600.1.1 - 1700.1.1，每月 2% 概率触发

**触发条件**：
- 国家拥有至少 5 个非农村省份。
- 国家拥有超过 5 个港口。
- 国家不是附庸国。
- 卡拉卡尔（karaikal）省份的拥有者：
  - 其首都所在大陆不是欧洲。
  - 拥有统治者。
- 卡拉卡尔（karaikal）省份没有 `building_type:trade_office` 建筑。
- 触发国拥有统治者。

**关键效果**：
- **选项 A (历史选项)**：
  - 花费 4 倍基础金额的金钱。
  - 社会价值观向重商主义方向移动。
  - 触发一个自定义提示。
  - 对卡拉卡尔的拥有者（`danish_india_target`）静默触发事件 `flavor_dan.1001`。
  - 发现一系列非洲和印度沿海地区（包括西北非海岸、西非海岸线、非洲湾、中非海岸线、南非海岸、莫桑比克海峡、索马里海、印度季风区、德干海区、锡兰地区、泰米尔地区）。
- **选项 B**：
  - 获得少量威望。
  - 社会价值观向自由贸易方向移动。

**背景介绍**：
该事件模拟了丹麦在17世纪寻求海外贸易与殖民扩张的历史进程。随着欧洲列强纷纷建立东印度公司以争夺亚洲贸易利益，丹麦也试图在印度次大陆建立自己的贸易据点。卡拉卡尔作为印度东南部的重要港口，成为丹麦东印度公司潜在的目标。此事件反映了丹麦王室与市民阶层（burghers）合作，通过特许状形式推动海外商业冒险，在重商主义政策指导下探索并建立通往印度及非洲海岸的贸易路线。

**完整事件代码**：
```pdx
flavor_dan.1000 = { #Danish-Indian Charter
	hide_portraits = yes
	type = country_event
	title = flavor_dan.1000.title
	desc = flavor_dan.1000.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1600.1.1
		to = 1700.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		location:karaikal.owner = {
			save_scope_as = danish_india_target
		}
		ruler ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		num_of_non_rural >= 5
		num_of_ports > 5
		is_subject = no
		location:karaikal = {
			owner = {
				capital.continent != continent:europe
				has_ruler = yes
			}
			not = { has_building = building_type:trade_office }
		}
		has_ruler = yes
	}

	option = {
		name = flavor_dan.1000.a
		historical_option = yes
		change_gold_effect = { scale = -4 }
		change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_right }

		custom_tooltip = flavor_dan.1000.tt
		scope:danish_india_target = {
			trigger_event_silently = { id = flavor_dan.1001 }
		}

		discover_area = area:nw_africa_coast_area
		discover_area = area:west_africa_coastline
		discover_area = area:gulf_of_africa_sea
		discover_area = area:central_africa_coastline_area
		discover_area = area:southern_africa_coast_area
		discover_area = area:mozambique_channel_area
		discover_area = area:somali_sea_area
		discover_area = area:indian_monsoon_area
		discover_area = area:deccan_sea_zones_area
		discover_area = area:sailan_area
		discover_area = area:tamil_land_area

	}
	option = {
		name = flavor_dan.1000.b
		add_prestige = prestige_weak_bonus
		change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_left }
	}
}
```