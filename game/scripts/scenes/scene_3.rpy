# Scene 3: Cafeteria (John)
label scene_3_cafeteria:

    scene bg cafeteria with fade
    play music bgm_cafeteria fadein 1.0
    play ambience sfx_overlapping_voices fadein 1.0

    m "Napakaraming mag-aaral dito. Sana ay makahanap ako ng mauupuan bago ako mahuli sa susunod kong klase." (what_italic=True)

    "Sa gilid ng mata ni [mc_name], may nakita siyang kumakaway sakanya."

    play sound sfx_footsteps
    show john happy with dissolve

    j happy "Hey! Riri texted me na you’re, like, looking for a seat. Come join us. Super dami pang space here!"

    m "tuloy-tuloy ang pagpapalit niya ng Ingles at Filipino sa iisang pangungusap… Conyo nga… Wala siguro siyang malay sa realidad." (what_italic=True)

    j neutral "Wait lang ha, can I ask something? How do jeepney routes work here in Baguio ba? I’ve been so confused since, like, kanina pa! I almost got on the wrong one earlier, that was so nakakahiya."

    call menu_scene_3_jeepney_routes

    j neutral "Anyway, I’m John. I’m a transferee from UST and I’m a 3rd year BFA student now. I’m really into avant-garde art and indie films lately. Ikaw ba, do you watch indie stuff din?"

    call menu_scene_3_indie_films

    m "Napakalalim ng pagtingin niya sa sining at mga pelikula… at napakagalang niya kahit nagbibiro. Grabe, nanghusga agad ako dahil lamang sa paraan niya ng pagsasalita." (what_italic=True)

    m "Ikinagagalak kong makilala ka, John. Pagkatapos nito, kailangan ko nang magtungo sa CAC para sa aking susunod na klase. Alam mo ba kung saan iyon?"

    j happy "Oh, that's my building! Just sabay to me after we eat and I’ll pakita it to you!"

    hide john with dissolve
    stop ambience fadeout 1.0
    stop music fadeout 1.0

    jump scene_4_cac
