# Scene 5 choices
label menu_scene_5_bagong_salta:

    menu:
        "Opo, bago lamang po ako rito. Naghahanap lang po ako ng lugar na pupuntahan.":
            m "Opo, bago lamang po ako rito. Naghahanap lang po ako ng lugar na pupuntahan."
            b happy "Ayun naman pala! Anong lugar ba 'yan? Baka kaya nating gawan ng paraan, pre!"
            m "Hinahanap ko po sana ang Lib Common Area."

        "Freshman po ako. Hindi ko pa po kabisado ang mga gusali rito.":
            m "Freshman po ako. Hindi ko pa po kabisado ang mga gusali rito."
            b happy "Ah, gets ko na! Bagong salta ka pala, erp! Chill ka lang, masasanay ka rin dito. Ang liit lang nitong campus e!"
            m "Sana nga po. Medyo nakalilito pa po kasi ang paligid."

    return

label menu_scene_5_pangalan:

    menu:
        "[mc_name] po. Ikinagagalak ko kayong makilala.":
            m "[mc_name] po. Ikinagagalak ko kayong makilala."
            b happy "Ay, pormal! Parang nasa job interview tayo ah! HAHAHA!"
            m "Pasensiya na po. Nakasanayan ko lamang ang ganitong paraan ng pakikipag-usap."

        "[mc_name] po. Ano naman po ang pangalan ninyo?":
            m "[mc_name] po. Ano naman po ang pangalan ninyo?"
            $ balbal_name = "PB"
            b happy "Ako si Princess pre! Pero puwede mo akong tawagin ng ganiyan. PB (Princess Bautista) na lang pre!"
            m "Ah, ganoon po ba. Ikinagagalak ko kayong makilala"

    return
