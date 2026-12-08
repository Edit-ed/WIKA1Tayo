# Scene 1: Classroom (Dan)
label scene_1_classroom:

    $ mc_name = renpy.input("Ano ang pangalan mo?", length=20).strip() or "MC"

    scene bg classroom with fade
    play music bgm_classroom fadein 1.0
    play ambience sfx_overlapping_voices fadein 1.0

    "Unang araw ng klase sa Unibersidad ng Pilipinas Bagiuo (UPB). Nagmula ka sa isang konserbatibong paaralan kung saan nag-iisa at mahigpit ang pamantayan sa pormal na pananalita."

    m "Unang araw na ng klase sa kolehiyo. Inaasahan kong magiging maayos at sistematiko ang mga magiging talakayan ngayon." (what_italic=True)

    play sound sfx_chair_sounds
    show dan neutral with dissolve

    "Isang lalaking naka-salamin at may bitbit na makapal na libro ang umupo sa bakanteng upuang sa tabi mo."

    d neutral "Dan Wagayen. 4th Year BS Physics. If you’re looking for a random seatmate, statistically, this row has a high probability of remaining unoccupied until our professor arrives."

    m "Paumanhin po. Maari ko po bang matanong sainyo kung ano ang nakasaad sa silabus hinggil sa takdang-aralin para sa susunod na linggo?"

    d neutral "Ang probability na magbago ang syllabus nang walang statistically significant na deviation mula sa parameters ng prof natin ay mababa. However, kailangan nating i-optimize ang input parameters mo sa course site upang maiwasan ang system error."

    m "sandali… statistically significant? Optimize? Parameters? Parang nasa gitna ako ng thesis defense kahit simple lang naman ang aking tanong." (what_italic=True)

    call menu_scene_1_jargon

    d neutral "Sa BS Physics, ito ang standard operational lexicon namin. Bawat sosyolek at disiplina ay may sariling paraan ng pagkakategorya ng reyalidad. Teka… napapansin kong sub-optimal ang sync ng laptop at schedule mo."

    play sound sfx_notification_sa_laptop

    m "Bakit biglang bumagal ang pag-load ng course site… at tila nagbabago nang paulit-ulit ang iskedyul?"

    d neutral "Kailangan nating i-optimize ang setup mo. May kaibigan akong 1st Year BS Computeere Science na magaling at mabilis mag-debug kahit crashing pa ang system. Ipapakilala kita sa kanya pagkatapos ng klase natin dito."

    m "Sige. Maraming salamat, Dan."

    hide dan with dissolve
    stop ambience fadeout 1.0
    stop music fadeout 1.0

    jump scene_2_css_bldg
