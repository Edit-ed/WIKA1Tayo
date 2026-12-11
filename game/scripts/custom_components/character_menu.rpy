default character_list = ["me", "dan", "riri", "john", "gigi", "balbal"]
default card_adj = ui.adjustment()

screen characters():
    tag menu

    use game_menu(_("Characters")):
        $ card_h = int(config.screen_height * 0.7)

        fixed:
            xfill True
            yfill True

            viewport:
                xsize 1400
                ysize card_h
                xalign 0.5 yalign 0.5
                xadjustment card_adj
                draggable True
                mousewheel "horizontal"

                hbox:
                    spacing 40
                    for name in character_list:
                        use character_card(name, card_h)

            textbutton "<" xalign 0.0 yalign 0.5 action SetField(card_adj, "value", card_adj.value - 540)
            textbutton ">" xalign 1.0 yalign 0.5 action SetField(card_adj, "value", card_adj.value + 540)