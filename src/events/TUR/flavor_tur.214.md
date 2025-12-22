## [flavor_tur.214] 维也纳围城

**时间范围**  
事件为一次性触发事件，无固定时间范围，但需满足触发条件。

**触发概率**  
无 `monthly_chance` 设定，满足触发条件后即可能触发。

**触发条件**  
- 国家标签为 **TUR**（奥斯曼帝国）
- 国家宗教属于 **穆斯林宗教组**
- 省份 **维也纳** 满足以下所有条件：
  - 被 **本国** 控制
  - 其拥有者与 **本国** 处于战争状态
  - 其拥有者的宗教组与 **本国** 宗教组不同
  - 拥有 **堡垒等级修正**（即 `modifier:fort_level > 0`）

**关键效果**  
**选项 A**（名称对应本地化键 `flavor_tur.214.a`）：
- 增加 **少量威望**（`prestige_mild_bonus`）
- 社会价值观改变：
  - 类型：**进攻 vs 防御**（`offensive_vs_defensive`）
  - 变化：**小幅向左移动**（`societal_value_minor_move_to_left`），即略微偏向进攻

**背景介绍**  
该事件模拟了奥斯曼帝国在穆斯林信仰下，成功控制并围攻敌方重要堡垒城市维也纳的情景。历史上，奥斯曼帝国曾多次试图攻占维也纳，尤其是1529年和1683年的两次著名围城，这些军事行动深刻影响了中欧的政治与宗教格局。事件反映了奥斯曼在对外扩张中，通过攻占关键要塞以提升国家威望并强化进攻性军事导向的决策时刻。

**完整事件代码**
```plaintext
flavor_tur.214 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.214.title
	desc = flavor_tur.214.desc

	fire_only_once = yes

	trigger = {
		tag = TUR
		religion.group = religion_group:muslim
		location:vienna = {
			controller = root
			owner = {
				is_at_war_with = root
				religion.group != root.religion.group
			}
			modifier:fort_level > 0
		}
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		location:vienna = {
			save_scope_as = target_location
			owner = {
				save_scope_as = target_country
				ruler_or_regent ?= {
					save_scope_as = target_character2

				}
			}
		}
	}

	option = {
		name = flavor_tur.214.a

		add_prestige = prestige_mild_bonus

		change_societal_value = {
			type = offensive_vs_defensive
			value = societal_value_minor_move_to_left
		}
	}
}
```