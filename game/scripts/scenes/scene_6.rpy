# Scene 6: Library (Balbal, ending)
label scene_6_library:

    scene bg hallway_papunta_sa_library_common_area with fade
    play music bgm_library fadein 1.0
    play sound sfx_footsteps
    play ambience sfx_mahinang_ingay_ng_mga_estudyante fadein 1.0
    show balbal happy with dissolve

    "Habang naglalakad sina [mc_name] at Balbal patungo sa Library Common Area, napansin ni [mc_name] ang pagiging palakaibigan nito. Hindi rin niya maiwasang maging mausisa sa paraan ng pagsasalita ni Balbal."

    m "Maaari ko po bang itanong kung saan ninyo nakasanayang gamitin ang ganitong paraan ng pananalita?"

    b neutral "Ay, pre! Normal na sa amin 'yan. Kinalakihan ko na rin kasi ang mga salitang ganyan. Sanayan lang, erp!"

    m "Ibig sabihin, ginagamit din po ito ng inyong mga kaibigan?"

    b happy "Syempre! Lalo na kapag magkakasama ang tropa. Mas mabilis ang chikahan kapag gets ng lahat ang mga banat mo."

    m "Napansin ko rin po na may mga salitang binabaligtad ninyo. Paano po ninyo iyon nagagawa?"

    b happy "Ah, trip mo malaman ang sikreto, pre? HAHAHA! Halimbawa, alam mo ba ang salitang erpat?"

    m "Erpat? Ano po ang ibig sabihin niyon?"

    b neutral "Tatay, pre! Baliktad na paraan ng pagsasabi ng pare!"

    m "(Nagulat) Kung gayon, binabago lamang ang pagkakaayos ng mga titik o pantig upang makabuo ng panibagong salita?"

    b happy "Ayun! Gets na gets mo, lods! May mga salitang binabaliktad, pinaiikli, o binabago ang tunog. Kaya minsan, kailangan mo talagang makisabay sa usapan!"

    m "Nakapagtataka. Hindi ko akalaing maaaring magkaroon ng panibagong kahulugan ang isang salita sa pamamagitan lamang ng pagbabago nito."

    b happy "Ganiyan talaga, pre! Creative ang mga tao pagdating sa salita. Basta nagkakaintindihan ang tropa, goods na!"

    "Habang nagpapatuloy sila sa paglalakad, lalong naging interesado si [mc_name] sa mga halimbawang ibinabahagi ni Balbal."

    call menu_scene_6_halimbawa

    stop ambience fadeout 1.0
    scene bg library_common_area with fade
    play ambience sfx_campus_ambience fadein 1.0
    show balbal happy with dissolve

    "Nakarating sina [mc_name] at Balbal sa Library Common Area. Habang naghahanap ng mauupuan, hindi pa rin mawala sa isip ni [mc_name] ang mga bagong salitang kaniyang natutuhan."

    b neutral "O, ayan na, pre! Dito muna tayo. Kumusta? May natutunan ka ba habang naglalakad?"

    m "Marami po! Hindi ko inaasahang napakaraming paraan upang baguhin at gamitin ang mga salita sa pang-araw-araw na usapan."

    b happy "HAHAHA! Welcome sa mundo ng balbal, erp! Hindi lang basta salita 'yan. Parte rin 'yan ng kung sino kami at kung paano kami makipag-usap sa isa't isa."

    m "Ngayon ko lamang po higit na nauunawaan na hindi iisa ang pamantayan ng paggamit ng wika. May sarili palang estilo ang bawat pangkat."

    b happy "Ayos! Mukhang hindi ka na ligaw sa mga salita, pre!"

    m "(Ngumiti) Marami pa po akong kailangang matutuhan, ngunit masasabi kong naging kawili-wili ang araw na ito."

    hide balbal with dissolve

    "Sa simpleng pag-uusap nila, natuklasan ni [mc_name] na ang mga salitang dati niyang hindi nauunawaan ay may sariling pinagmulan at kahulugan. Napagtanto niyang ang wika ay patuloy na nagbabago kasabay ng mga taong gumagamit nito."

    stop ambience fadeout 4.0
    stop music fadeout 4.0
    scene black with fade

    centered "WAKAS"

    return
