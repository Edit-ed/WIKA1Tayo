define character_info = {
    "dan": ("Dan Wagayen", "Jargon"),
    "riri": ("Rhea Mae 'Riri' Macaraeg", "Jejemon"),
    "john": ("John Leñon", "Conyo"),
    "gigi": ("Gino 'Gigi' Dalisay", "Bekimon"),
    "balbal": ("Princess 'PB' Bautista", "Balbal"),
    "me": ("[mc_name]", "Player"),
}

screen character_card(name, h):
    imagebutton:
        idle Transform("card " + name, fit="contain", xsize=2000, ysize=h)
        action Show("card_zoom", dissolve, name=name)

screen card_zoom(name):
    modal True
    zorder 200

    add Solid("#000000cc")

    button:
        xfill True
        yfill True
        action Hide("card_zoom", dissolve)

    add Transform("card " + name, fit="contain",
            xsize=int(config.screen_width * 0.9),
            ysize=int(config.screen_height * 0.9)) at card_zoom_in xalign 0.5 yalign 0.5

transform card_zoom_in:
    zoom 0.8
    alpha 0.0
    easein 0.25 zoom 1.0 alpha 1.0