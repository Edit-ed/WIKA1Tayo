# Scene 4: CAC (Gigi)
label scene_4_cac:

    scene bg cac with fade
    play music bgm_cac fadein 1.0
    play ambience sfx_campus_ambience fadein 1.0
    show gigi happy with dissolve

    g neutral "Hi, mhiee! Sino itech bagong fes? Parang ngayon lang kita na-spot anech?"

    call menu_scene_4_freshie

    g neutral "Ay! Anes ba ang program mo, mhie?"

    m "BALL po."

    g surprised "BALL?! Hala, mhie! Bakitush andinech ka sa Comm? Hinahanap mo ba ang room TBA?"

    call menu_scene_4_room_tba

    g neutral "Anyway, mhie! Today mo lang ba narinig ganitech na pagsasalita? Para kang lost e."

    call menu_scene_4_bekimon

    g neutral "Anyway, mhie! Gay lingo o Bekimon ang tawag diyan! May sarili kaming mga salita at paraan ng pagpapahayag. Bongga, 'di ba?"

    m "Ah, ganoon po ba. Ngayon ko lamang po nalaman iyon."

    g neutral "Yasss! Hayaan mo, next time tuturuan kita ng mga Bekimon words para hindi ka na lost sa mga chika namin!"

    m "Maraming salamat po. Mukhang marami pa po akong kailangang matutuhan dito."

    g neutral "Walang anuman, mhie! Tara na at hanapin na natin ang room mo!"

    play sound sfx_footsteps
    stop ambience fadeout 2.0

    "Iniwan na ni Gigi si [mc_name] habang naglalakad."

    hide gigi with dissolve
    stop music fadeout 1.0

    jump scene_5_css_lobby
