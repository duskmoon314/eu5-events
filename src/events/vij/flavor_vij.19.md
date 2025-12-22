## [flavor_vij.19] 维贾亚纳加尔王朝的遗产

**时间范围**：1350.1.1 - 1500.1.1（每月 2% 概率）

**触发条件**：
- 人物 `vij_harihara_sangama` 已死亡。
- 人物 `vij_bukka_raya_sangama` 已死亡。
- 国家拥有变量 `vij_harihara_or_bukka_raya_conquered_madurai_flag`。
- 国家拥有 `madurai` 地区。

**关键效果**：
- **选项 A** (`flavor_vij.19.a`)：
  - 在首都创建一件艺术品：
    - 类型：诗歌 (`work_of_art_type:poem`)
    - 关键字：`madhura_vijayam`
    - 品质：85
  - 减少金钱（规模系数 -2）。
- **选项 B** (`flavor_vij.19.b`)：
  - 增加少量威望惩罚 (`prestige_mild_penalty`)。

**背景介绍**：
该事件发生在南印度的维贾亚纳加尔帝国。在王朝的两位重要奠基者——哈里哈拉一世和布卡·拉亚一世——都已去世，且帝国已成功征服并控制马杜赖地区后，国家面临一个关于如何纪念这一成就和塑造帝国文化遗产的抉择。事件反映了帝国在军事扩张后，转向文化建设和内部巩固的阶段。

**完整事件代码**：
```pdx
flavor_vij.19 = { #GRAVEYARD?
	hide_portraits = yes
	type = country_event
	title = flavor_vij.19.title
	desc = flavor_vij.19.desc

	fire_only_once = yes

	historical_info = flavor_vij.19.historical_info

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	dynamic_historical_event = {
		tag = VIJ
		from = 1350.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	trigger = {
		character:vij_harihara_sangama = {
			is_alive = no
		}
		character:vij_bukka_raya_sangama = {
			is_alive = no
		}
		has_variable = vij_harihara_or_bukka_raya_conquered_madurai_flag
		owns = location:madurai
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.19.a

		capital = {
			create_art = {
				quality = 85
				type = work_of_art_type:poem
				key = madhura_vijayam
			}
		}

		change_gold_effect = { scale = -2 }
	}


	option = {
		name = flavor_vij.19.b

		add_prestige = prestige_mild_penalty
	}
}
```