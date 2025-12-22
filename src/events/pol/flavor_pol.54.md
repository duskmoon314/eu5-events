## flavor_pol.54 波兰对弗斯霍瓦的领土主张

### 时间范围
**1340.1.1 - 1350.1.1**，在此期间每月有 **20%** 的概率触发。

### 触发条件
- 波兰（POL）**不拥有**，也**不通过附庸国拥有**弗斯霍瓦（`location:wschowa`）地区。

### 关键效果
**选项 A: `flavor_pol.54.a` (历史选项)**
- 获得对弗斯霍瓦（`location:wschowa`）当前所有者的**征服省份（`cb_conquer_province`）** 宣战理由。
- 社会价值观 **“好战 vs 和解”** 向“好战”方向发生轻微移动（`societal_value_minor_move_to_left`）。

**选项 B: `flavor_pol.54.b`**
- 弗斯霍瓦（`location:wschowa`）的当前所有者对波兰（ROOT）获得一个名为 **`pol_gave_up_on_wschowa`** 的负面意见修正。
- 波兰（ROOT）的**正统性**受到轻微惩罚（`legitimacy_mild_penalty`）。

### 背景介绍
该事件反映了14世纪中叶波兰王国对弗斯霍瓦地区的领土诉求。历史上，该地区是波兰与邻国（如波西米亚）之间反复争夺的焦点。波兰国王卡齐米日三世（Casimir III the Great）在位期间，致力于统一和巩固波兰领土，对弗斯霍瓦等边境地区的控制权是其外交与军事政策的重要部分。此事件模拟了波兰在未能直接控制该地区时，选择通过武力主张权利或放弃主张以维持外交关系的决策点。

### 完整事件代码
```plaintext
flavor_pol.54 = {
	type = country_event

	title = flavor_pol.54.title
	desc = flavor_pol.54.desc
	historical_info = flavor_pol.54.historical_info
	dynamic_historical_event = {
		tag = POL
		from = 1340.1.1
		to = 1350.1.1
		monthly_chance = 20
	}

	trigger = {
		NOT = {
			location:wschowa = {
				is_owned_by_target_or_subject = { owner = ROOT }
			}
		}
	}

	fire_only_once = yes
	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		location:wschowa = {
			save_scope_as =target_location
		}
		c:BOH = { save_scope_as = POL_boh_scope }
	}

	option = {
		name = flavor_pol.54.a

		historical_option = yes

		add_casus_belli =  { type = casus_belli:cb_conquer_province target = location:wschowa.owner province = location:wschowa.province }

		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_minor_move_to_left
		}
	}

	option = {
		name = flavor_pol.54.b

		location:wschowa.owner = {
			add_opinion = {
				target = ROOT
				modifier = pol_gave_up_on_wschowa
			}
		}

		add_legitimacy = legitimacy_mild_penalty
	}
}
```