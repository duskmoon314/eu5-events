## flavor_swi.1003 苏黎世谋杀之夜 - 行会宪法被拒

**时间范围**：1339.1.1 - 1360.1.1，每月 8% 概率

**触发条件**：
- 拥有 `zurich` 地区。
- 角色 `zur_rudolf_brun` 是当前统治者。
- 拥有变量 `zur_guild_constitution_declined`。

**关键效果**：
- **选项 A**：
  - 将新创建的骑士 `Wizli Wisso` 设置为新统治者。
  - 以刺杀方式杀死当前统治者 `zur_rudolf_brun`。

**背景介绍**：
该事件模拟了14世纪中叶瑞士地区，特别是苏黎世城邦内部的政治动荡。在行会宪法提议被拒绝后，城市内部矛盾激化，最终导致了针对现任统治者的暴力政变。事件中登场的骑士 `Wizli Wisso` 代表了贵族阶层对城市控制权的争夺，反映了中世纪晚期瑞士城市国家中行会、贵族与市民之间复杂的权力斗争。

**完整事件代码**：
```txt
flavor_swi.1003 = { #Murder Night of Zurich - Guild Constitution declined
	type = country_event
	title = flavor_swi.1003.title
	desc = flavor_swi.1003.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SWI
		tag = BCH
		tag = STG
		tag = ZUR
		tag = SYZ
		tag = GLR
		tag = URI
		tag = OBW
		tag = LCU
		tag = SIT
		tag = BRN
		tag = SLT
		tag = NEU
		tag = BAS
		tag = LSA
		tag = KYB
		tag = TRN
		tag = GNV
		tag = SCL
		tag = WER
		from = 1339.1.1
		to = 1360.1.1
		monthly_chance = 8
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		ruler = {
			save_scope_as = target_ruler
		}
		create_character = { #Kinght Wizli Wisso
			first_name = name_wizli
			last_name = Wisso
			adm = { 30 70 }
			dip = { 20 50 }
			mil = { 40 70 }
			min_age = 40
			birth_location = location:zurich
			culture = culture:high_alemannic
			estate = estate_type:nobles_estate
			save_scope_as = target_new_ruler
		}
	}

	trigger = {
		owns = location:zurich
		character:zur_rudolf_brun = {
			is_ruler = yes
		}
		has_variable = zur_guild_constitution_declined
	}

	option = {
		name = flavor_swi.1003.a

		set_new_ruler = scope:target_new_ruler
		kill_character = {
			target = character:zur_rudolf_brun
			reason = assassination
			killer = ruler
		}
	}
}
```