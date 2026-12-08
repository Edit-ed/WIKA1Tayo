# Characters
define m = Character('Me')
define j = Character('John', image='john') #John Leñon, conyo
define g = Character('Gigi', image='gigi') #"Gino 'Gigi' Dalisay", bekimon
define r = Character('Riri', image='riri') #Rhea Mae 'Riri' Macaraeg, jejemon
define a = Character('Amara', image='amara') #Amara Calimag, formal
define d = Character('Dan', image='dan') #Dan Wagayen, jargon
define b = Character('balbal_name', dynamic=True, image='balbal') #Princess 'PB' Bautista, balbal/baliktad

# Variables
default mc_name = "MC"
default balbal_name = "Balbal"

# Backgrounds
transform fit_screen:
    xysize (config.screen_width, config.screen_height)
    fit "cover"

image bg classroom = At("images/bg/classroom.png", fit_screen)
image bg css_bldg = At("images/bg/css_bldg.png", fit_screen)
image bg cafeteria = At("images/bg/cafeteria.png", fit_screen)
image bg cac = At("images/bg/cac.png", fit_screen)
image bg css_lobby = At("images/bg/css_lobby.png", fit_screen)
image bg hallway_papunta_sa_library_common_area = At("images/bg/hallway_papunta_sa_library_common_area.png", fit_screen)
image bg library_common_area = At("images/bg/library_common_area.png", fit_screen)

# Background music
define audio.bgm_classroom = "audio/bgm/classroom.ogg"
define audio.bgm_css_bldg = "audio/bgm/css_bldg.ogg"
define audio.bgm_cafeteria = "audio/bgm/cafeteria.ogg"
define audio.bgm_cac = "audio/bgm/cac.ogg"
define audio.bgm_css_lobby = "audio/bgm/css_lobby.ogg"
define audio.bgm_library = "audio/bgm/library.ogg"

# Ambience (looping)
define audio.sfx_overlapping_voices = "audio/sfx/overlapping_voices.ogg"
define audio.sfx_campus_ambience = "audio/sfx/campus_ambience.ogg"
define audio.sfx_mahinang_ingay_ng_mga_estudyante = "audio/sfx/mahinang_ingay_ng_mga_estudyante.ogg"

# Sound effects
define audio.sfx_chair_sounds = "audio/sfx/chair_sounds.ogg"
define audio.sfx_notification_sa_laptop = "audio/sfx/notification_sa_laptop.ogg"
define audio.sfx_typing_on_phone_keyboard = "audio/sfx/typing_on_phone_keyboard.ogg"
define audio.sfx_message_notification = "audio/sfx/message_notification.ogg"
define audio.sfx_fast_typing_on_mechanical_keyboard = "audio/sfx/fast_typing_on_mechanical_keyboard.ogg"
define audio.sfx_boot_up_ng_laptop = "audio/sfx/boot_up_ng_laptop.ogg"
define audio.sfx_footsteps = "audio/sfx/footsteps.ogg"
define audio.sfx_footsteps_approaching = "audio/sfx/footsteps_approaching.ogg"

# Ambience channel
init python:
    renpy.music.register_channel("ambience", "sfx", loop=True)
