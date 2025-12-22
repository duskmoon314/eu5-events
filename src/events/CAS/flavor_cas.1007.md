## flavor_cas.1007 格拉纳达赢得阿尔普哈拉斯战争

**时间范围**：1550.1.1 - 1640.1.1（每月 100% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家未处于战争状态。
- 国家宗教为天主教。

**关键效果**：
- **历史选项**：`flavor_cas.1007.a`
  - 将国家宗教改为逊尼派。
  - 将统治者及其家族成员的宗教改为逊尼派。
  - 隐藏效果：在该国拥有的所有省份中，将 90% 的天主教人口分裂并转为逊尼派。

**背景介绍**：
该事件模拟了格拉纳达王国在阿尔普哈拉斯战争（1568-1571年）中获胜后的一个历史转折点。阿尔普哈拉斯战争是西班牙南部摩里斯科人（被迫改信天主教的穆斯林后裔）反抗西班牙王室宗教压迫的起义。事件假设格拉纳达赢得了这场战争，并选择恢复伊斯兰教作为国教，从而逆转了该地区强制性的宗教同化进程，对人口结构和国家信仰产生了深远影响。

**完整事件代码**：
```txt
flavor_cas.1007 = { #Granada won Alpujarras War
	hide_portraits = yes
	fire_only_once = yes
	title = flavor_cas.1007.title
	desc = flavor_cas.1007.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = GRA
		from = 1550.1.1
		to = 1640.1.1
		monthly_chance = 100
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:clergy background = pop_type:soldiers }

		ruler = {
			save_scope_as = target_character
		}
	}

	trigger = {
		has_ruler = yes
		at_war = no
		religion = religion:catholic
	}

	option = {
		name = flavor_cas.1007.a
		historical_option = yes

		custom_tooltip = flavor_cas.1007.tt1
		change_religion = religion:sunni
		change_religion_for_ruler_and_family = { country = ROOT religion = religion:sunni }
		hidden_effect = {
			every_owned_location = {
				every_pop = {
					limit = {
						owner = root
						religion = religion:catholic
					}
					split_pop = {
						fraction = 0.9
						religion = religion:sunni
					}
				}
			}
		}
	}
}
```