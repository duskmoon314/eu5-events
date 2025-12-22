## flavor_tur.73 皮瑞·雷斯地图集

**时间范围与触发概率**
此事件为动态历史事件，无固定的 `from` 和 `to` 日期范围。当触发条件满足时，事件会立即发生，无 `monthly_chance` 概率限制。

**触发条件**
- 人物 `tur_piri_reis`（皮瑞·雷斯）必须存活。

**关键效果**
- **选项 A**：
  - 获得少量威望加成 (`prestige_mild_bonus`)。
  - 获得国家修正 `maps_of_piri_reis_modifier`，持续20年（若已存在则叠加并延长持续时间）。
  - 如果尚未探索以下海域区域，则立即发现它们：
    - 西加勒比海区域 (`west_caribbean_sea_area`)
    - 东加勒比海区域 (`east_caribbean_sea_area`)
    - 安的列斯海区域 (`antilles_sea_area`)
    - 巴西海域区域 (`brazil_sea_zones_area`)
    - 大西洋北赤道区域 (`atlantic_north_equatorial_area`)
    - 西北非海岸区域 (`nw_africa_coast_area`)
    - 圭亚那海域区域 (`guayana_sea_zones_area`)
    - 伊斯帕尼奥拉区域 (`hispaniola_area`)

**背景介绍**
此事件是 `flavor_tur.72` 事件的后续。皮瑞·雷斯是奥斯曼帝国著名的海军上将、地理学家和制图师。他最著名的成就是绘制了包含美洲部分海岸线的世界地图，这些地图以其惊人的准确性而闻名，甚至在欧洲探险家抵达之前就描绘了一些地区。该事件模拟了皮瑞·雷斯的地图集为奥斯曼帝国带来的知识优势，包括声望的提升和对新世界海域的早期地理认知。

**完整事件代码**
```pdx
flavor_tur.73 = { #The Maps of Piri Reis, triggered by flavor_tur.72
	type = country_event
	title = flavor_tur.73.title
	desc = flavor_tur.73.desc

	historical_info = flavor_tur.73.historical_info


	trigger = {

		character:tur_piri_reis = {
  			is_alive = yes
   		}
	}

	immediate = {

		character:tur_piri_reis = { save_scope_as = piri_reis }
	}

	option = {
		name = flavor_tur.73.a

		add_prestige = prestige_mild_bonus

		add_country_modifier = { modifier = maps_of_piri_reis_modifier years = 20 mode = add_and_extend }

		if = {
			limit = {
				NOT = {
					area:west_caribbean_sea_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:west_caribbean_sea_area
		}
		if = {
			limit = {
				NOT = {
					area:east_caribbean_sea_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:east_caribbean_sea_area
		}
		if = {
			limit = {
				NOT = {
					area:antilles_sea_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:antilles_sea_area
		}
		if = {
			limit = {
				NOT = {
					area:brazil_sea_zones_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:brazil_sea_zones_area
		}
		if = {
			limit = {
				NOT = {
					area:atlantic_north_equatorial_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:atlantic_north_equatorial_area
		}
		if = {
			limit = {
				NOT = {
					area:nw_africa_coast_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:nw_africa_coast_area
		}
		if = {
			limit = {
				NOT = {
					area:guayana_sea_zones_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:guayana_sea_zones_area
		}
		if = {
			limit = {
				NOT = {
					area:hispaniola_area  = {
						any_location_in_area = {
							is_discovered_by = root
						}
					}
				}
			}
			discover_area = area:hispaniola_area
		}
	}
}
```