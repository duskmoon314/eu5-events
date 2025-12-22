## flavor_brapru.1808 普鲁士的韦劳条约

**时间范围**  
1657.1.1 - 1660.1.1  
每月 5% 概率

**触发条件**  
- 国家为勃兰登堡（Brandenburg）
- 勃兰登堡是普鲁士（Prussia）的宗主国
- 勃兰登堡与普鲁士处于和平状态
- 勃兰登堡拥有“普鲁士的韦劳条约”任务
- 勃兰登堡未拥有变量 `pru_wehlau_success`
- 勃兰登堡未拥有变量 `pru_wehlau_failure`

**关键效果**  
**选项 A：接受条约（历史选项）**
- 取消普鲁士的附属国地位
- 勃兰登堡获得大量威望
- 勃兰登堡获得国家修正“普鲁士权力投射评级提升”（持续25年）
- 将普鲁士重新变为勃兰登堡的附庸国（类型：附庸）
- 勃兰登堡失去大量正统性
- 勃兰登堡的社会价值观“好战 vs 和解”大幅向右移动（趋向好战）
- 为勃兰登堡设置变量 `pru_wehlau_success`

**选项 B：拒绝条约**
- 勃兰登堡的社会价值观“进攻 vs 防御”小幅向左移动（趋向防御）
- 勃兰登堡获得针对普鲁士宗主国的宣战理由“破坏我国稳定”
- 为勃兰登堡设置变量 `pru_wehlau_failure`

**背景介绍**  
韦劳条约（又称韦劳-布龙贝格条约）是1657年勃兰登堡选帝侯腓特烈·威廉与波兰-立陶宛联邦签订的条约。在第二次北方战争（大洪水时代）的背景下，该条约标志着勃兰登堡外交政策的关键转折。条约规定，勃兰登堡放弃对波兰的效忠，转而与瑞典结盟，并获得了对普鲁士公国的完全主权，使其摆脱了波兰的宗主权。这一事件是勃兰登堡-普鲁士国家崛起并最终成为普鲁士王国的重要一步。

**完整事件代码**
```plaintext
flavor_brapru.1808 = {
	hide_portraits = yes
	type = country_event
	title = flavor_brapru.1808.title
	desc = flavor_brapru.1808.desc
	historical_info = flavor_brapru.1808.historical_info

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		save_scope_as = overlord_of_prussia
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_brapru.1808.a

		historical_option = yes

		cancel_subject = c:PRU
		show_as_tooltip = {
			scope:bra_from = {
				add_prestige = prestige_severe_bonus
				add_country_modifier = {
					modifier = PRU_increase_power_projection_rating
					years = 25
				}
			}
			c:PRU = {
				make_subject_of = {
					target = scope:bra_from
					type = subject_type:vassal
				}
			}
		}

		add_legitimacy = legitimacy_severe_penalty
		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_large_move_to_right
		}

		scope:bra_from = {
			set_variable = pru_wehlau_success
		}
	}

	option = {
		name = flavor_brapru.1808.b

		show_as_tooltip = {
			scope:bra_from = {
				change_societal_value = {
					type = offensive_vs_defensive
					value = societal_value_minor_move_to_left
				}
				add_casus_belli = {
					type = casus_belli:cb_destabilized_our_state
					target = c:PRU.overlord
				}
			}
		}

		scope:bra_from = {
			set_variable = pru_wehlau_failure
		}
	}

	after = {
		scope:bra_from = {
			trigger_event_non_silently = flavor_brapru.1809
		}
	}
}
```