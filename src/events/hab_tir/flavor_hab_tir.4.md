## flavor_hab_tir.4 蒂罗尔的新王朝

**时间范围**：1350.1.1 - 1390.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有君主。
- 君主的家族属于以下之一：
  - 维特尔斯巴赫王朝 (`dynasty:wittelsbach_dynasty`)
  - 哈布斯堡王朝 (`dynasty:habsburg_dynasty`)
  - 卢森堡王朝 (`dynasty:luxembourg_dynasty`)
- 至少满足以下条件之一：
  - 上巴伐利亚 (`c:UBV`) 的君主家族与本国君主家族相同。
  - 巴伐利亚 (`c:BAV`) 的君主家族与本国君主家族相同。
  - 奥地利 (`c:HAB`) 的君主家族与本国君主家族相同。
  - 波西米亚 (`c:BOH`) 的君主家族与本国君主家族相同。

**关键效果**：
- **选项 A：维特尔斯巴赫家族统治蒂罗尔！** (`flavor_hab_tir.4.a`)
  - **触发条件**：本国君主属于维特尔斯巴赫王朝。
  - **效果**：
    - 如果巴伐利亚 (`c:BAV`) 的君主家族与本国相同：
      - 移除与巴伐利亚的敌对关系 (`remove_rival`)。
      - 与巴伐利亚建立同盟 (`create_alliance`)。
      - 巴伐利亚对本国获得“王朝盟友”好感度修正 (`add_opinion ... opinion_dynastic_allies`)。
    - 如果上巴伐利亚 (`c:UBV`) 的君主家族与本国相同：
      - 移除与上巴伐利亚的敌对关系 (`remove_rival`)。
      - 与上巴伐利亚建立同盟 (`create_alliance`)。
      - 上巴伐利亚对本国获得“王朝盟友”好感度修正 (`add_opinion ... opinion_dynastic_allies`)。
- **选项 B：哈布斯堡家族统治蒂罗尔！** (`flavor_hab_tir.4.b`)
  - **触发条件**：本国君主属于哈布斯堡王朝。
  - **效果**：
    - 移除与奥地利 (`c:HAB`) 的敌对关系 (`remove_rival`)。
    - 与奥地利建立同盟 (`create_alliance`)。
    - 奥地利对本国获得“王朝盟友”好感度修正 (`add_opinion ... opinion_dynastic_allies`)。
- **选项 C：卢森堡家族统治蒂罗尔！** (`flavor_hab_tir.4.c`)
  - **触发条件**：本国君主属于卢森堡王朝。
  - **效果**：
    - 移除与波西米亚 (`c:BOH`) 的敌对关系 (`remove_rival`)。
    - 与波西米亚建立同盟 (`create_alliance`)。
    - 波西米亚对本国获得“王朝盟友”好感度修正 (`add_opinion ... opinion_dynastic_allies`)。

**背景介绍**：
在14世纪中后期，蒂罗尔伯国的统治权成为周边强大王朝争夺的焦点。维特尔斯巴赫、哈布斯堡和卢森堡这三个显赫的家族都试图通过联姻或继承将其影响力延伸至这一战略要地。本事件模拟了当蒂罗尔由这些外来王朝的成员统治时，可能引发的政治格局变化。新君主通常会寻求与其母国或同王朝的其他国家结盟，利用家族纽带巩固自身在蒂罗尔的统治，并改变该地区的外交关系网络。

**完整事件代码**：
```pdx
flavor_hab_tir.4 = { #The new dynasty takes charge of Tirol
	type = country_event
	title = flavor_hab_tir.4.title
	desc = flavor_hab_tir.4.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = TIR
		from = 1350.1.1
		to = 1390.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		ruler ?= {
			save_scope_as = target_ruler
		}
	}

	trigger = {
		has_ruler = yes
		ruler = {
			OR = {
				dynasty = dynasty:wittelsbach_dynasty
				dynasty = dynasty:habsburg_dynasty
				dynasty = dynasty:luxembourg_dynasty
			}
		}
		OR = {
			c:UBV ?= { ruler.dynasty = root.ruler.dynasty }
			c:BAV ?= { ruler.dynasty = root.ruler.dynasty }
			c:HAB ?= { ruler.dynasty = root.ruler.dynasty }
			c:BOH ?= { ruler.dynasty = root.ruler.dynasty }
		}
	}

	option = { #Wittelsbacher reign in Tirol!
		name = flavor_hab_tir.4.a

		trigger = {
			ruler = {
				dynasty = dynasty:wittelsbach_dynasty
			}
		}

		if = {
			limit = {
				c:BAV ?= { ruler.dynasty = root.ruler.dynasty }
			}
			remove_rival = c:BAV
			create_alliance = { target = c:BAV }
			add_opinion = { target = c:BAV modifier = opinion_dynastic_allies }
		}
		else_if = {
			limit = {
				c:UBV ?= { ruler.dynasty = root.ruler.dynasty }
			}
			remove_rival = c:UBV
			create_alliance = { target = c:UBV }
			add_opinion = { target = c:UBV modifier = opinion_dynastic_allies }
		}
	}

	option = { #Habsburgs reign in Tirol!
		name = flavor_hab_tir.4.b

		trigger = {
			ruler = {
				dynasty = dynasty:habsburg_dynasty
			}
		}
		remove_rival = c:HAB
		create_alliance = { target = c:HAB }
		add_opinion = { target = c:HAB modifier = opinion_dynastic_allies }
	}

	option = { #Luxembourgs reign in Tirol!
		name = flavor_hab_tir.4.c

		trigger = {
			ruler = {
				dynasty = dynasty:luxembourg_dynasty
			}
		}
		remove_rival = c:BOH
		create_alliance = { target = c:BOH }
		add_opinion = { target = c:BOH modifier = opinion_dynastic_allies }
	}
}
```