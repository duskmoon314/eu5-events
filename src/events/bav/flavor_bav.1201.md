## flavor_bav.1201 建筑师更迭

**时间范围**：无明确 `from` 与 `to` 日期限制，触发后立即执行。
**触发概率**：无 `monthly_chance` 设置，满足条件即可能触发。

**触发条件**：
- 国家拥有慕尼黑（Munich）地区。
- 名为 Agostino Barelli（脚本ID：`agostino_barelli_script`）的人物存在。

**关键效果**：
- **选项 A（历史选项）**：
  - 获得少量威望加成（`prestige_mild_bonus`）。
  - 人物 Agostino Barelli 被移至博洛尼亚（Bologna）的所有国。
  - 新创建的人物 Henry Zuccalli 被移至本国。
  - 在慕尼黑（Munich）地区创建一件艺术作品（`theatinerkirche_art`）：
    - 类型：纪念碑（`work_of_art_type:monument`）。
    - 艺术家：Henry Zuccalli。
    - 品质：基于 Henry Zuccalli 的建筑师技能（`artist_skill = 0.77`）在特定范围内随机生成（计算值在 77 至 95 之间）。
- **选项 B**：
  - 遭受少量威望惩罚（`prestige_mild_penalty`）。
  - 新创建的人物 Henry Zuccalli 被移至贝林佐纳（Bellinzona）的所有国。
  - 在慕尼黑（Munich）地区创建一件艺术作品（`theatinerkirche_art`）：
    - 类型：纪念碑（`work_of_art_type:monument`）。
    - 艺术家：Agostino Barelli。
    - 品质：基于 Agostino Barelli 的建筑师技能在特定范围内随机生成（计算值取决于其技能值，上限为 95）。

**背景介绍**：
该事件模拟了巴伐利亚选侯国在17世纪后期的一项关键建筑决策。当时，慕尼黑的地标性建筑——特亚蒂纳教堂（Theatinerkirche）的建造工作面临建筑师人选的更迭。原建筑师阿戈斯蒂诺·巴雷利（Agostino Barelli）可能因设计争议或宫廷偏好变化而被考虑替换。事件反映了统治者需要在延续原设计或启用新锐建筑师恩里科·祖卡利（Henry Zuccalli，又名 Enrico Zuccalli）之间做出选择，这一决定不仅影响建筑的艺术品质，也关乎王室威望。

**完整事件代码**：
```plaintext
flavor_bav.1201 = {
	type = country_event

	title = flavor_bav.1201.title
	desc = flavor_bav.1201.desc

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	trigger = {
		owns = location:munich
		exists = character:agostino_barelli_script
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:clergy_estate }

		create_character = { #https://en.wikipedia.org/wiki/Enrico_Zuccalli
			first_name = name_henry
			last_name = Zuccalli
			birth_date = 1642.1.1
			birth_location = location:bellinzona
			culture = culture:lombard
			religion = religion:catholic
			estate = estate_type:burghers_estate
			artist = architect
			artist_skill = 0.77
			script = henry_zuccalli_script
			save_scope_as = henry_zuccalli_scope
		}
		character:agostino_barelli_script = {
			save_scope_as = agostino_barelli_scope
		}
		if = {
			limit = { exists = work_of_art:theatinerkirche_art }
			destroy_art = work_of_art:theatinerkirche_art
		}
	}

	option = {
		name = flavor_bav.1201.a
		historical_option = yes
		add_prestige = prestige_mild_bonus
		scope:agostino_barelli_scope = { move_country = location:bologna.owner }
		scope:henry_zuccalli_scope = { move_country = root }
		location:munich = {
			create_art = {
				artist = scope:henry_zuccalli_scope
				quality = {
					integer_range = {
						min = {
							value = 100
							multiply = scope:henry_zuccalli_scope.artist_skill
						}
						max = 95
					}
				}
				type = work_of_art_type:monument
				key = theatinerkirche_art
			}
		}
	}
	option = {
		name = flavor_bav.1201.b

		add_prestige = prestige_mild_penalty
		scope:henry_zuccalli_scope = { move_country = location:bellinzona.owner }
		location:munich = {
			create_art = {
				artist = scope:agostino_barelli_scope
				quality = {
					integer_range = {
						min = {
							value = 100
							multiply = scope:agostino_barelli_scope.artist_skill
						}
						max = 95
					}
				}
				type = work_of_art_type:monument
				key = theatinerkirche_art
			}
		}
	}
}
```