## flavor_cas.1003 阿尔普哈拉斯第一次叛乱

**时间范围**：无具体日期限制（`from` 与 `to` 未定义），事件仅可触发一次（`fire_only_once = yes`）

**触发概率**：无每月概率（`monthly_chance` 未定义）

**触发条件**：
- 国家宗教为天主教（`religion = religion:catholic`）
- 完全控制格拉纳达地区（`own_entire_area = area:granada_area`）
- 完全控制安达卢西亚地区（`own_entire_area = area:andalusia_area`）

**关键效果**：
- **选项 A**（`name = flavor_cas.1003.a`）：
  - 国家稳定性遭受极端惩罚（`add_stability = stability_extreme_penalty`）
  - 在格拉纳达地区或安达卢西亚地区内，所有属于安达卢西文化（`culture = culture:andalusi`）且效忠于本国的民众（`pop`）：
    - 民众满意度遭受终极惩罚（`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`）
    - 民众效忠对象转变为“阿尔普哈拉斯叛军”（`change_pop_allegiance = scope:alpujarras_rebels`）

**背景介绍**：
该事件模拟了西班牙收复失地运动后，在格拉纳达和安达卢西亚地区爆发的阿尔普哈拉斯第一次叛乱。当地残留的安达卢西（摩尔）文化民众因宗教与文化压迫，以及对天主教统治的不满，组织起民族主义性质的武装反抗。事件反映了西班牙统一初期，在 newly conquered 领土上整合不同文化与宗教群体时所面临的严峻挑战与内部动荡。

**完整事件代码**：
```txt
flavor_cas.1003 = { #First Rebellion of the Alpujarras
	hide_portraits = yes
	type = country_event
	title = flavor_cas.1003.title
	desc = flavor_cas.1003.desc

	fire_only_once = yes

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_peasants_foreign_religion_pop_type_effect = yes
		create_rebel = {
			category = nationalist
			name = alpujarras_rebels
			save_scope_as = alpujarras_rebels
			culture = culture:andalusi
		}
	}

	trigger = {
		religion = religion:catholic
		own_entire_area = area:granada_area
		own_entire_area = area:andalusia_area
	}

	option = {
		name = flavor_cas.1003.a

		add_stability = stability_extreme_penalty
		custom_tooltip = {
			text = alpujarras_rebels_joining
			every_owned_location = {
				limit = {
					OR = {
						area = area:granada_area
						area = area:andalusia_area
					}
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:andalusi
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
					change_pop_allegiance = scope:alpujarras_rebels
				}
			}
		}
	}
}
```