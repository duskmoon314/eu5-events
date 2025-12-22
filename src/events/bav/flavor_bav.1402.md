## flavor_bav.1402 慕尼黑巴洛克扩建

**时间范围**：1690.1.1 - 1800.1.1，每月 3% 概率触发  
**触发条件**：
- 国家为巴伐利亚（`tag = BAV`）
- 首都位于慕尼黑（`location:munich`）
- 首都拥有建筑 `building_type:munich_residenz_renaissance_expansion`
- 国家拥有君主
- 君主行政能力（`adm`）≥ 50
- 已接纳启蒙思潮（`institution:enlightenment`）

**关键效果**：
- **选项 A**（`flavor_bav.1402.a`）：
  - 在慕尼黑建造建筑 `building_type:munich_residenz_baroque_expansion`
  - 获得少量威望（`prestige_mild_bonus`）
- **选项 B**（`flavor_bav.1402.b`）：
  - 获得金钱（`change_gold_effect`，倍率 2.00）
  - 损失少量威望（`prestige_mild_penalty`）

**背景介绍**：  
在启蒙时代，巴伐利亚选帝侯国首都慕尼黑的统治者宫殿（慕尼黑王宫）已历经文艺复兴时期的扩建。随着时代思潮的变迁与君主对行政与艺术的追求，宫廷面临新的抉择：是继续投入资源，将宫殿扩建为更宏伟的巴洛克风格，以彰显国力与文化影响力；还是将资金用于其他更务实的领域，以充实国库。

**完整事件代码**：
```plaintext
flavor_bav.1402 = {
    type = country_event
    title = flavor_bav.1402.title
    desc = flavor_bav.1402.desc

    fire_only_once = yes
    dynamic_historical_event = {
        tag = BAV
        from = 1690.1.1
        to = 1800.1.1
        monthly_chance = 3
    }

	image = "gfx/interface/illustrations/institutions/renaissance.dds"

    trigger = {
        capital = {
			this = location:munich
			has_building = building_type:munich_residenz_renaissance_expansion
		}
		has_ruler = yes
        ruler = { adm >= 50 }
		has_embraced_institution = institution:enlightenment
    }

	immediate = {
		save_scope_as = target_country
		capital = { save_scope_as = target_location }
		ruler ?= { save_scope_as = target_ruler }
	}

    option = {
        name = flavor_bav.1402.a
		location:munich = {
			construct_building = {
				building_type = building_type:munich_residenz_baroque_expansion
			}
		}
        add_prestige = prestige_mild_bonus
    }
    option = {
        name = flavor_bav.1402.b
		change_gold_effect = { scale = 2.00 }
        add_prestige = prestige_mild_penalty
    }
}
```