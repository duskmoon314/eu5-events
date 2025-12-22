## flavor_tim.15 帖木儿帝国宫廷联姻

**时间范围**：1390.1.1 - 1420.1.1（每月 5% 概率触发）

**触发条件**：
- 国家为帖木儿帝国（`tag = TIM`）。
- 统治者或其摄政王位继承人是男性（`is_legally_male = yes`）且符合结婚条件（`character_can_marry_trigger = yes`）。

**关键效果**：
- **选项 A (`flavor_tim.15.a`)**：
  - 将创建的女性角色（古阿尔·沙德）移入本国。
  - 为该女性角色添加持续终身的修正 `tim_empress_of_the_people`。
  - 使当前统治者或其摄政王位继承人（`scope:target_character`）与该女性角色结婚。
- **选项 B (`flavor_tim.15.b`)**：
  - 增加贵族阶层（`estate_type:nobles_estate`）的阶层满意度（`estate_satisfaction_mild_bonus`）。
  - 将当前统治者或其摄政王位继承人（`scope:target_character`）流放（`banish_character = yes`）。

**背景介绍**：
此事件模拟了帖木儿帝国（Timurid Empire）在其鼎盛时期（约14世纪末至15世纪初）可能发生的宫廷政治联姻。帖木儿帝国由帖木儿建立，是一个庞大但内部结构复杂的帝国，其统治依赖于对各部落、贵族和军事精英的巧妙平衡。通过引入一位出身于帝国境内某地（随机选择）贵族家庭、拥有卓越行政（87）和外交（76）能力的女性角色，事件反映了帝国统治者通过婚姻巩固权力、拉拢地方精英或安抚贵族阶层的潜在政治策略。选择与此人联姻可以带来一位强有力的政治盟友，而拒绝则可能需要通过其他方式（如给予贵族特权）来维持统治稳定。

**完整事件代码**：
```pdx
flavor_tim.15 = {
	type = country_event
	title = flavor_tim.15.title
	desc = flavor_tim.15.desc
	historical_info = flavor_tim.15.historical_info

	dynamic_historical_event = {
		tag = TIM
		from = 1390.1.1
		to = 1420.1.1
		monthly_chance = 5
	}
	fire_only_once = yes

	trigger = {
		ruler_or_heir_if_regent ?= {
			is_legally_male = yes
			character_can_marry_trigger = yes
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_heir_if_regent ?= {
			save_scope_as = target_character
		}

		random_owned_location = {
			create_dynasty_from_location = random
			last_dynasty_in_location = { save_scope_as = target_dynasty } #Can't seem to find a proper dynasty for her
		}
		create_character = {
			first_name = name_goar
			last_name = shad
			adm = 87
			dip = 76
			mil = 52
			birth_date = 1370.6.3
			birth_location = location:samarkand
			culture = root.culture
			religion = root.religion
			dynasty = scope:target_dynasty
			female = yes
			estate = estate_type:nobles_estate
			add_trait = trait:intricate_web_weaver
			save_scope_as = target_character2
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_tim.15.a

		scope:target_character2 = {
			move_country = root
			add_character_modifier = {
				mode = add_and_extend
				modifier = tim_empress_of_the_people
				years = -1
			}
		}
		scope:target_character = {
			marry_character = scope:target_character2
		}
	}

	option = {
		name = flavor_tim.15.b

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
		scope:target_character = { banish_character = yes }
	}
}
```