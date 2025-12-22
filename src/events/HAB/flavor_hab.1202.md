## flavor_hab.1202 施拉德明矿业条例

**时间范围**：1400.1.1 - 1440.1.1，每月 1% 概率触发

**触发条件**：
- 拥有施拉德明（Schladming）地区
- 已启用“德意志矿业法”（german_mining_law）政策

**关键效果**：
- **历史选项**：颁布施拉德明矿业条例
  - 花费 2 年国库收入（change_gold_effect = { scale = -2 }）
  - 将矿业专家莱昂纳德·埃克尔扎因（Leonard Egkelzain）引入本国
  - 为国内所有拥有以下任一矿产资源的地区，添加持续 100 年的“施拉德明矿业条例”（schladming_bergordnung）修正：
    - 银、铁、金、铜、铅、锡、宝石、明矾、大理石、水银、煤、石料、硝石

**背景介绍**：
该事件模拟了15世纪初，哈布斯堡王朝（HAB）、施蒂里亚（STY）和蒂罗尔（TIR）等德意志地区国家在施拉德明地区颁布重要矿业法规的历史进程。施拉德明矿业条例（Schladminger Bergbrief）是中世纪晚期德意志矿业法发展的重要里程碑，它规范了采矿权、税收和矿工权利，旨在促进矿业生产并吸引专业人才，对中欧地区的矿业经济发展产生了深远影响。

**完整事件代码**：
```txt
flavor_hab.1202 = { #Schladminger Bergbrief
	type = country_event
	title = flavor_hab.1202.title
	desc = flavor_hab.1202.desc

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_iron.dds"

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		tag = STY
		tag = TIR
		from = 1400.1.1
		to = 1440.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		create_character = {
			first_name = name_leonard
			last_name = Egkelzain
			min_age = 30
			birth_location = location:schladming
			culture = culture:danube_bavarian
			adm = 81
			dip = 57
			mil = 21
			estate = estate_type:burghers_estate
			create_in_limbo = yes
			save_scope_as = target_character
		}
	}

	trigger = {
		owns = location:schladming
		has_policy = german_mining_law
	}

	option = {
		name = flavor_hab.1202.a
		historical_option = yes

		change_gold_effect = { scale = -2 }
		scope:target_character = {
			move_country = root
		}
		custom_tooltip = flavor_hab.1202.a.tt
		hidden_effect = {
			every_owned_location = {
				limit = {
					OR = {
						raw_material = goods:silver
						raw_material = goods:iron
						raw_material = goods:goods_gold
						raw_material = goods:copper
						raw_material = goods:lead
						raw_material = goods:tin
						raw_material = goods:gems
						raw_material = goods:alum
						raw_material = goods:marble
						raw_material = goods:mercury
						raw_material = goods:coal
						raw_material = goods:stone
						raw_material = goods:saltpeter
					}
				}
				add_location_modifier = {
					modifier = schladming_bergordnung
					years = 100
					mode = add_and_extend
				}
			}
		}
	}
}
```