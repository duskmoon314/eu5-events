## flavor_nov.23 诺夫哥罗德联盟提议

**时间范围**：无具体日期范围（`from` 和 `to` 未定义），事件仅触发一次（`fire_only_once = yes`）。

**触发条件**：此事件代码片段未包含 `trigger` 字段，因此触发条件需参考游戏内其他相关脚本或前置事件。通常，此类事件由特定条件或前置事件（如 `flavor_nov.22`）触发。

**关键效果**：
- **选项 A：玛尔法·博列茨卡娅说的是实话！**
  - **外交关系**：
    - 莫斯科公国（`scope:muscovy_country`）对玩家国家的好感度增加修正 `nov_accepted_alliance_with_novgorod`。
    - 诺夫哥罗德（`scope:novgorod_country`）对玩家国家的好感度增加修正 `nov_accepted_alliance_with_us`。
  - **联盟建立**：与诺夫哥罗德建立同盟关系。
  - **隐藏效果**：
    1. 在7天后，诺夫哥罗德将静默触发事件 `flavor_nov.24`。
    2. 人物玛尔法·博列茨卡娅（`scope:marfa_boretskaya`）将移居至诺夫哥罗德。
  - **AI 选择概率**：100%（`factor = 1`）。

- **选项 B：这些俄罗斯人的事务与我们无关（历史选项）**
  - **外交关系**：
    - 莫斯科公国对玩家国家的好感度增加修正 `nov_refused_alliance_with_novgorod`。
    - 诺夫哥罗德对玩家国家的好感度增加修正 `nov_refused_alliance_with_us`。
  - **隐藏效果**：
    1. 在7天后，诺夫哥罗德将静默触发事件 `flavor_nov.25`。
    2. 人物玛尔法·博列茨卡娅将移居至诺夫哥罗德。
  - **AI 选择概率**：100%（`factor = 1`）。

**背景介绍**：该事件围绕15世纪诺夫哥罗德共和国与莫斯科大公国之间的权力斗争展开。玛尔法·博列茨卡娅是诺夫哥罗德一位富有影响力的贵族遗孀，她积极游说周边势力，尤其是立陶宛大公国，以寻求对抗莫斯科扩张的盟友。此事件模拟了玩家（可能扮演立陶宛或其他相关国家）面临的选择：是响应博列茨卡娅的呼吁，与诺夫哥罗德结盟共同对抗莫斯科，还是置身事外，避免卷入罗斯诸公国的内部冲突。

**完整事件代码**：
```plaintext
flavor_nov.23 = {
	type = country_event
	fire_only_once = yes
	title = flavor_nov.23.title
	desc = flavor_nov.23.desc
	image = "gfx/interface/illustrations/government/diplomacy_illustration.dds"
	
	#Marfa Boretskaya speaks with the truth!
	option = {
		name = flavor_nov.23.a
		reverse_add_opinion = {
			target = scope:muscovy_country
			modifier = nov_accepted_alliance_with_novgorod
		}
		reverse_add_opinion = {
			target = scope:novgorod_country
			modifier = nov_accepted_alliance_with_us
		}
		create_relation = {
			first = this
			second = scope:novgorod_country
			type = relation_type:alliance
		}
		hidden_effect = {
			scope:novgorod_country = {
				trigger_event_silently = {
					id = flavor_nov.24
					days = 7
				}
			}
			scope:marfa_boretskaya = {
				move_country = scope:novgorod_country
			}
		}
		ai_chance = {
			factor = 1
		}
	}
	#These affairs among Russians are not our business
	option = {
		name = flavor_nov.23.b
		historical_option = yes
		reverse_add_opinion = {
			target = scope:muscovy_country
			modifier = nov_refused_alliance_with_novgorod
		}
		reverse_add_opinion = {
			target = scope:novgorod_country
			modifier = nov_refused_alliance_with_us
		}
		hidden_effect = {
			scope:novgorod_country = {
				trigger_event_silently = {
					id = flavor_nov.25
					days = 7
				}
			}
			scope:marfa_boretskaya = {
				move_country = scope:novgorod_country
			}
		}
		ai_chance = {
			factor = 1
		}
	}
}
```