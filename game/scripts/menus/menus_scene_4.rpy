# Scene 4 choices
label menu_scene_4_freshie:

    menu:
        "Ah, eh. Freshie po ako.":
            m "Ah, eh. Freshie po ako."
            g surprised "Ay! Freshie pala! Welcome, mhie! Bakitush anditetch ka sa Comm?"

        "Hindi magsasalita.":
            m "..."
            g curious "Hala, mhie! Tahimik lang? Freshie ka ba mowm?"

            menu:
                "Opo, freshie po.":
                    m "Opo, freshie po."
                    g neutral "Ay! Freshie pala! Welcome, mhie! Bakitush anditetch ka sa Comm?"

                "Tatango lamang.":
                    "Tumango si [mc_name]."
                    g neutral "Ahhh, freshie nga! Welcome, mhie! Bakitush anditetch ka sa Comm?"

    return

label menu_scene_4_room_tba:

    menu:
        "Opo... Saan po ba iyon?":
            m "Opo... Saan po ba iyon?"
            g neutral "Hala, mhie! Hindi mo ba alam kung nasaan? Kaloka! Buti na lang at anditetch ako!"
            m "Pasensiya na po. Hindi ko pa kasi kabisado ang lugar."

        "TBA? Opo, iyon nga!":
            m "TBA? Opo, iyon nga!"
            g surprised "HAHAHA! Ay, mhie! Alam mo pala! Akala ko naman lost ka na sa universe!"
            m "Medyo nalilito lamang po ako sa paghahanap ng silid."

    return

label menu_scene_4_bekimon:

    menu:
        "Opo. Hindi ko po maintindihan ang mga sinasabi ninyo.":
            m "Opo. Hindi ko po maintindihan ang mga sinasabi ninyo."
            g neutral "Ay, kaya pala! Baka naman akala mo kung anong language ang gamit ko, mhie!"

        "Para po kayong gumagamit ng ibang wika. Para kayong alien magsalita.":
            m "Para po kayong gumagamit ng ibang wika. Para kayong alien magsalita."
            g surprised "ALIEN?! Hala, mhie! Grabe ka naman sa'kin! HAHAHA!"

    return
