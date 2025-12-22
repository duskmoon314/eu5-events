## flavor_vij.15 维查耶纳伽尔王朝的传承

### 时间范围
- **事件窗口**：游戏开始后持续有效（无特定 `from` 和 `to` 日期限制）
- **触发概率**：满足条件后一次性触发（`fire_only_once = yes`，无 `monthly_chance`）

### 触发条件
- **国家标签**：必须为 **VIJ**（维查耶纳伽尔帝国）
- **人物状态**：
  - 角色 `vij_harihara_sangama` **已死亡**
  - 角色 `vij_bukka_raya_sangama` **是当前统治者**

### 关键效果
- **选项名称**：`flavor_vij.15.a`
- **效果**：
  - 增加 **合法性**（`legitimacy_mild_bonus`）
  - 对当前统治者或摄政（`target_character`）添加角色修正：
    - **修正项**：`vij_bukka_raya_reign`
    - **持续时间**：永久（`years = -1` 表示无限期）

### 背景介绍
该事件标志着维查耶纳伽尔帝国（Vijayanagara Empire）早期权力从创始人哈里哈拉·桑伽马（Harihara Sangama）向其兄弟布卡·拉亚·桑伽马（Bukka Raya Sangama）的平稳过渡。哈里哈拉去世后，布卡·拉亚继位，巩固了桑伽马王朝的统治，并继续推动帝国的扩张与行政改革，为南印度这一重要印度教帝国的稳定与发展奠定了基础。

### 完整事件代码
```txt
flavor_vij.15 = { #GRAVEYARD
	type = country_event
	title = flavor_vij.15.title
	desc = flavor_vij.15.desc

	fire_only_once = yes

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		tag = VIJ
		character:vij_harihara_sangama ?= {
			is_alive = no
		}
		character:vij_bukka_raya_sangama ?= {
			is_ruler = yes
		}
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:clergy background = pop_type:nobles }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		character:vij_harihara_sangama = {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_vij.15.a

		add_legitimacy = legitimacy_mild_bonus
		scope:target_character = {
			add_character_modifier = {
				modifier = vij_bukka_raya_reign
				years = -1
				mode = add
			}
		}
	}
}
```