## [flavor_jap_kor.2] 朝鲜团结抗敌

**时间范围**  
无具体起止日期（无 `from` 和 `to` 字段），事件触发概率未指定（无 `monthly_chance` 字段）。

**触发条件**  
事件代码中未直接定义 `trigger` 字段，因此无明确触发条件。事件可能由其他机制（如脚本、战争状态等）触发。

**关键效果**  
- **选项 A**（`flavor_jap_kor.2.a`）：
  - 获得大量政府权力（`add_government_power = government_power_extreme_bonus`）
  - 增加人力储备，数值为最大人力值的 10%（`add_manpower = { value = max_manpower multiply = 0.1 }`）
  - 为国家添加持续 10 年的修正 `kor_solidarity_against_adversity`（`add_country_modifier = { mode = replace modifier = kor_solidarity_against_adversity years = 10 }`）

**背景介绍**  
此事件模拟了朝鲜在面临外部军事威胁（尤其是来自日本或其他敌对势力）时，国内上下团结一致、共御外侮的历史情境。通过动员人力、集中政府权力并激发民族凝聚力，朝鲜试图在危机中强化自身防御与抵抗能力。

**完整事件代码**  
```plaintext
flavor_jap_kor.2 = {
	type = country_event
	title = flavor_jap_kor.2.title
	desc = flavor_jap_kor.2.desc
	
	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		if = {
			limit = {
				is_ai = no
			}
			scope:from_country = {
				event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
			}
		}		
		
		"war_with_country(scope:from_country)" = {
			save_scope_as = target_war
		}
	}

	option = {
		name = flavor_jap_kor.2.a
		
		add_government_power = government_power_extreme_bonus
		add_manpower = {
			value = max_manpower
			multiply = 0.1
		}

		add_country_modifier = {
			mode = replace
			modifier = kor_solidarity_against_adversity
			years = 10
		}
	}
}
```