# Scene 1 choices: reply to Dan
label menu_scene_1_jargon:

    menu:
        "Paumanhin, ngunit maaari mo bang ipaliwanag iyan sa mas payak na paraan? Hindi ko lubos na maunawaan ang mga termino na iyan.":
            m "Paumanhin, ngunit maaari mo bang ipaliwanag iyan sa mas payak na paraan? Hindi ko lubos na maunawaan ang mga termino na iyan."
            d angry "Valid point. Ang ibig kong sabihin, bihirang magbago ang silabus."
            m "Mas malinaw na iyon."

        "Hindi ba mas mainam kung gagamit tayo ng karaniwang pananalita upang maging malinaw ang ating usapan?":
            m "Hindi ba mas mainam kung gagamit tayo ng karaniwang pananalita upang maging malinaw ang ating usapan?"
            d neutral "Ang “karaniwan” ay relative sa komunidad na gumagamit nito. Para sa amin sa larangang ito na katulad sa’kin ang pananalita, precise ang mga salitang iyan dahil may tiyak silang kahulugan na hindi kayang sakupin ng general phrasing."
            m "Hindi siya nagpatinag sa sinabi ko. Tila hindi siya sang-ayon na may iisang karaniwang pamantayan sa lahat ng pagkakataon." (what_italic=True)

        "Kawili-wili ang paggamit mo ng mga terminong iyan. Ganyan ba talaga kayo mag-usap sa inyong larangan?":
            m "Kawili-wili ang paggamit mo ng mga terminong iyan. Ganyan ba talaga kayo mag-usap sa inyong larangan?"
            d happy "Affirmative. Kapag lab o problem set ang pinag-uusapan, mas mabilis magkaintindihan gamit ang technical terms."
            m "Nakakapanibago, pero may lohika pala sa likod ng mga salitang iyon." (what_italic=True)

    return
