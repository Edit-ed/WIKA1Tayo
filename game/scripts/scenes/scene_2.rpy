# Scene 2: CSS building (Dan, Riri)
label scene_2_css_bldg:

    scene bg css_bldg with fade
    play music bgm_css_bldg fadein 1.0
    show dan neutral with dissolve
    play sound sfx_typing_on_phone_keyboard

    m "Maraming salamat sa pag-akay sa akin dito, Dan. Sana nga ay maayos pa ang laptop ko."

    d neutral "Sinabi niya nang in-transit siya."

    "Ipinakita ni Dan ang phone niya kay [mc_name]."

    play sound sfx_message_notification

    "CHAT NI RIRI KAY DAN" "3t0 p@pUnta na m3ee!! w41t lNG pHH0wzZzx! xD"

    m "Ano ito? Hindi man lang kumpleto o tama ang baybay! Paano niya maaayos ang laptop ko kung ganito siya magsulat?" (what_italic=True)

    d neutral "O siya, kailangan ko na pumunta sa susunod kong klase. System handoff muna."

    hide dan with dissolve
    show riri happy with dissolve

    r happy "e0w phhhOwZx!! s0wRy 4t n4T@gaaalaN~ AquoüHhh po i70, z1 riiR1! p4t1ngin phooowz ng l@pt0P nIyo!!"

    call menu_scene_2_riri

    show riri neutral
    play sound sfx_fast_typing_on_mechanical_keyboard

    m "sampung minuto pa lang… pero naaayos niya na agad laptop ko? Hindi lamang siya marunong, napakahusay niya!" (what_italic=True)

    play sound sfx_boot_up_ng_laptop

    r happy "AaaYAn nA ph0wz! gud tO 9o na p0Whhhz ul17 yan!"

    m "Maraming salamat, Riri. Tunay ngang kahanga-hanga ang iyong kasanayan. Maaari ko bang itanong kung saang direksiyon matatagpuan ang cafeteria para sa aking pananghalian?"

    r neutral "dir37sO lng powhhhz jan 74p0z l1ko z4 kaliwA, may zHor7¢Ut pHooWzz dun! kUng wla kaN9 k4saam4, M4y fr1eendz aqUouHhh dün. 8@ka güS7o m0 silan9 sam4HhhAn?"

    m "Salamat ulit, Riri! Malaking tulong iyan lalo na’t bago pa lamang ako sa kampus."

    r happy "s1ge3 pHhoWzz, 90r@ N@ aaquoüh 5@ neext claa55 ko! b@bU5h!"

    hide riri with dissolve
    stop music fadeout 1.0

    jump scene_3_cafeteria
