# Asset placement, relative to game/ (variables are defined in scripts/characters.rpy)
# images/bg/classroom.png - Scene 1
# images/bg/css_bldg.png - Scene 2
# images/bg/cafeteria.png - Scene 3
# images/bg/cac.png - Scene 4
# images/bg/css_lobby.png - Scene 5
# images/bg/hallway_papunta_sa_library_common_area.png - Scene 6
# images/bg/library_common_area.png - Scene 6
# images/sprites/name/{name} {emotion}.png
# audio/bgm/classroom.ogg - Scene 1
# audio/bgm/css_bldg.ogg - Scene 2
# audio/bgm/cafeteria.ogg - Scene 3
# audio/bgm/cac.ogg - Scene 4
# audio/bgm/css_lobby.ogg - Scene 5
# audio/bgm/library.ogg - Scene 6
# audio/sfx/overlapping_voices.ogg - Scene 1, 3
# audio/sfx/campus_ambience.ogg - Scene 4, 6
# audio/sfx/mahinang_ingay_ng_mga_estudyante.ogg - Scene 6
# audio/sfx/chair_sounds.ogg - Scene 1
# audio/sfx/notification_sa_laptop.ogg - Scene 1
# audio/sfx/typing_on_phone_keyboard.ogg - Scene 2
# audio/sfx/message_notification.ogg - Scene 2
# audio/sfx/fast_typing_on_mechanical_keyboard.ogg - Scene 2
# audio/sfx/boot_up_ng_laptop.ogg - Scene 2
# audio/sfx/footsteps.ogg - Scene 3, 4, 6
# audio/sfx/footsteps_approaching.ogg - Scene 5

# screen pause_hub():
#     tag menu

#     vbox:
#         textbutton "Characters" action ShowMenu("characters")
#         textbutton "Preferences" action ShowMenu("preferences")
#         textbutton "Save" action ShowMenu("save")
#         textbutton "Load" action ShowMenu("load")
#         textbutton "Resume" action Return()

# define config.game_menu_action = ShowMenu("pause_hub")
# default _game_menu_screen = "pause_hub"

# Game start
label start:

    jump scene_1_classroom
