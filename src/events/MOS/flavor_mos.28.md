## flavor_mos.28 莫斯科大公国/俄罗斯的宗教与艺术建设

### 时间范围
- **起始日期**：1337年1月1日
- **结束日期**：1437年1月1日
- **触发概率**：每月 1% 概率

### 触发条件
- 国家宗教为 **东正教**
- 省份 **莫斯科** 满足以下所有条件：
  - 其所有者为当前国家
  - 其控制者为当前国家
  - 拥有至少1级的 **克里姆林宫** 建筑
- 国家拥有统治者
- 国家 **未处于战争状态**

### 关键效果
#### 选项 A：flavor_mos.28.a
- **历史选项**：是
- 消耗 **4** 倍基础值的金币
- 在省份 **莫斯科** 执行以下操作：
  - 如果该省份没有 **大教堂** 建筑，则建造一座
  - 创建一件艺术品：
    - 类型：纪念碑
    - 关键标识：uspensky_sobor
    - 品质：80
  - 为市场添加一个持续 **5年** 的临时需求：`demand:mos_uspensky_sobor_construction`
- 为 **神职人员阶层** 增加 **严重满意加成**
- 显示自定义提示：`flavor_mos.28.tt1`
- AI选择权重因子：1

#### 选项 B：flavor_mos.28.b
- 为国家主流文化增加 **温和的文化传统加成**
- AI选择权重因子：0.5

#### 选项 C：flavor_mos.28.c
- 改变社会价值观：**进攻性与防御性** 向 **右侧** 移动
- 显示自定义提示：`flavor_mos.28.tt2`
- AI选择权重因子：0.5

### 背景介绍
该事件模拟了14至15世纪莫斯科大公国（及其继承者俄罗斯）在和平时期，于其核心统治区域莫斯科进行的重大宗教与文化建设。事件的核心是建造乌斯宾斯基大教堂（圣母安息主教座堂），这是俄罗斯东正教历史上最重要的大教堂之一，常作为沙皇加冕和总主教的安葬地。其建造不仅是一项宗教工程，也象征着莫斯科作为俄罗斯政治与宗教中心的崛起，并会带动相关资源需求，影响国内各阶层（尤其是神职人员）的态度。其他选项则代表了国家可能选择将资源投入到文化发展或军事导向的政策上。

### 完整事件代码
```plaintext
flavor_mos.28 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_mos.28.title
	desc = flavor_mos.28.desc

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 1
	}


	trigger = {

		religion = religion:orthodox

		location:moscow = {
			owner = root
			controller = root
			has_building_with_at_least_one_level = kremlin
		}
		has_ruler = yes
		at_war = no

	}


	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_mos.28.a
		historical_option = yes

		change_gold_effect = { scale = -4 }

		location:moscow = {
			if = {
				limit = {
					NOT = {
						has_building = building_type:cathedral
					}
				}
				construct_building = {
					building_type = building_type:cathedral
				}
			}
			create_art = {
				quality = 80
				type = work_of_art_type:monument
				key = uspensky_sobor
			}
			market = {
				add_temporary_demand = {
					type = demand:mos_uspensky_sobor_construction
					years = 5
				}
			}
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }

		custom_tooltip = flavor_mos.28.tt1

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.28.b

		culture = {
			add_cultural_tradition = cultural_tradition_mild_bonus
		}

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_mos.28.c

		change_societal_value = {
			type = offensive_vs_defensive
			value = societal_value_move_to_right
		}

		custom_tooltip = flavor_mos.28.tt2

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.28.historical_info

}
```