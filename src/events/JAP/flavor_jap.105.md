## flavor_jap.105 忠义南投

**时间范围**  
1336.1.1-1450.1.1，每月 5% 概率

**触发条件**  
- 国家标签为 `STC`（南朝）。
- 国家 `JAP`（日本，北朝）存在。
- 国家 `JAP` 拥有名为 `jap_ashikaga_tadayoshi` 的角色。
- 该角色拥有角色修正 `jap_tadayoshi_remove_from_court`。

**关键效果**  
- **历史选项**：接受足利尊氏（及其盟友）可能有助于对抗北朝。
  - 获得 `100` 金钱。
  - 获得轻度稳定性加成。
  - 获得轻度威望加成。
  - 获得轻度陆军传统加成。
  - 为国家添加持续 `15` 年的修正 `jap_tadayoshi_arrival_to_stc`。
  - 角色 `jap_ashikaga_tadayoshi` 将移居至 `STC` 国家。
  - 移除该角色的修正 `jap_tadayoshi_remove_from_court`。
  - 为该角色添加持续至游戏结束的修正 `jap_tadayoshi_serves_stc`。

**背景介绍**  
此事件模拟了日本南北朝时期（1336-1392年）的关键政治动态。足利尊氏（Ashikaga Tadayoshi）是室町幕府初代将军足利尊氏的弟弟，也是幕府初期的重要军事和政治领袖。在南北朝对峙期间，将领或贵族因内部矛盾、权力斗争或个人野心而转换阵营、投靠南朝（STC）的情况时有发生。本事件即代表了尊氏（或其政治盟友）可能脱离北朝（JAP）的中央政权，转而向南朝效忠，这为南朝带来了军事人才、声望和实质性的资源，以期增强其对抗北朝的力量。

**完整事件代码**
```pdx
flavor_jap.105 = { # Arrival of Tadayoshi to the South Court # For STC
	type = country_event
	fire_only_once = yes

 	title = flavor_jap.105.title
 	desc = flavor_jap.105.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

 	immediate = {
		character:jap_ashikaga_tadayoshi ?= { save_scope_as = ask_tadayoshi }
		ruler_or_regent ?= {
			save_scope_as = our_ruler
		}
		c:JAP ?={
			ruler_or_regent ?= {
				save_scope_as = jap_ruler
			}
		}
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
 	}

 	option = { # Him and his allies may prove useful against the (JAP_tag)
		name = flavor_jap.105.a
		historical_option = yes
		show_as_tooltip = {
			scope:ask_tadayoshi = {
				move_country = c:STC
			}
		}
		add_stability = stability_mild_bonus
		add_prestige = prestige_mild_bonus
		add_army_tradition = army_tradition_mild_bonus
		add_gold = 100
		add_country_modifier = { modifier = jap_tadayoshi_arrival_to_stc years = 15 mode = add }
		scope:ask_tadayoshi = {
			remove_character_modifier = jap_tadayoshi_remove_from_court
			add_character_modifier = {
				modifier = jap_tadayoshi_serves_stc
				years = -1
				mode = add
			}
		}
 	}
}
```