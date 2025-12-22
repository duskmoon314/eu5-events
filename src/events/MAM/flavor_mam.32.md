## [flavor_mam.32] 马穆鲁克精炼骑兵术

**时间范围**：1300.1.1 - 1500.1.1（每月 10% 概率触发）

**触发条件**：
- 国家标签为 `MAM`（马穆鲁克苏丹国）。
- 陆军传统值大于等于 50。
- 国家未处于破产状态。
- 国家未处于战争状态。

**关键效果**：
- **选项 A** (`flavor_mam.32.a`)：
  - 减少相当于 6 个月收入的国库资金。
  - 获得少量陆军传统加成。
  - 解锁并授予名为 `mam_refined_furusiyya` 的阶层特权。
- **选项 B** (`flavor_mam.32.b`)：
  - 获得少量陆军传统惩罚。

**背景介绍**：
在14至15世纪，马穆鲁克苏丹国以其精锐的骑兵部队闻名于世。这些被称为“马穆鲁克”的军事精英阶层，其训练、装备和战术体系（即“Furusiyya”骑兵术）是维持其军事优势的核心。此事件反映了马穆鲁克统治者面临的选择：是投入巨资进一步精炼和提升其核心骑兵部队的战斗力，还是维持现状，将资源用于他处。

**完整事件代码**：
```plaintext
flavor_mam.32 = {
	type = country_event
	title = flavor_mam.32.title
	desc = flavor_mam.32.desc
	image = "gfx/interface/illustrations/units/army_cavalry_4_middle_east_gfx.dds"

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MAM
		from = 1300.1.1
		to = 1500.1.1
		monthly_chance = 10
	}

	trigger = {
		army_tradition >= 50
		is_during_bankruptcy = no
		at_war = no
	}

	option = {
		name = flavor_mam.32.a
		change_gold_effect = { scale = -6 }
		add_army_tradition = army_tradition_mild_bonus
		unlock_estate_privilege_effect = { type = mam_refined_furusiyya }
		grant_estate_privilege = estate_privilege:mam_refined_furusiyya
	}

	option = {
		name = flavor_mam.32.b
		add_army_tradition = army_tradition_mild_penalty
	}
}
```