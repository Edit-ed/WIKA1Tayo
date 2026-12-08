# Scene 5: CSS lobby (Balbal)
label scene_5_css_lobby:

    scene bg css_lobby with fade
    play music bgm_css_lobby fadein 1.0

    "Matapos ang pakikipagkilala kay Gigi, nagpatuloy si [mc_name] sa paghahanap ng susunod na lugar na kailangan niyang puntahan. Napadpad siya sa CSS Lobby. Hindi pamilyar sa kaniya ang paligid kaya panay ang tingin niya sa mga karatula at direksiyon."

    "Tumingin si [mc_name] sa paligid."

    m "Mukhang hindi yata ito ang tamang daan. Saan kaya ako dapat pumunta?" (what_italic=True)

    play sound sfx_footsteps_approaching

    "Napansin ng isang estudyanteng napadaan ang tila pagkalito ni [mc_name]. Nilapitan niya ito upang alamin kung kailangan nito ng tulong."

    show balbal neutral with dissolve

    b neutral "Uy, pre! Ba't ka diyan nakatengga? Para kang nawawalang sisiw sa gitna ng palengke ah!"

    m "(Nagulat) Paumanhin? Ako po ba ang tinutukoy ninyo?"

    b happy "Syempre, ikaw lang naman ang mukhang ligaw rito, erp! Anong ganap? May hinahanap ka ba?"

    m "Sandali... \"Nakatengga\"? \"Nawawalang sisiw\"? Hindi ko po lubos na maunawaan ang inyong sinasabi."

    b happy "HAHAHA! Ibig sabihin, bakit ka lang diyan nakatayo? Mukha ka kasing ligaw, pre!"

    m "Ah, ganoon po ba. Pasensiya na. Hindi pa kasi ako masyadong pamilyar dito e."

    b neutral "Ahhh, freshie ka siguro! Anong trip mo rito sa CSS, pre?"

    call menu_scene_5_bagong_salta

    b neutral "O, teka! Saan ka ba talaga papunta?"

    m "Sa Lib Common Area po. Tama po ba ang direksiyong ito?"

    b happy "Ayos! Sakto, pre! Doon din ang lakad ko. Tara, sabay na tayo!"

    m "Maraming salamat po. Malaking tulong po iyon."

    b neutral "Walang anuman, erp! By the way, ano nga palang pangalan mo?"

    call menu_scene_5_pangalan

    stop music fadeout 1.0

    jump scene_6_library
