my_sprite = sprites.create(img("""
    . . . . 8 8 8 8 8 8 . . . . . .
    . . . . 8 1 8 8 1 8 . . . . . .
    . . . . 8 8 8 8 8 8 . . . . . .
    . . . . 8 1 1 1 1 8 . . . . . .
    . . . . 8 8 8 8 8 8 . . . . . .
    . . . . . . 8 8 . . . . . . . .
    . . . . . . 8 8 . . . . . . . .
    . . . . 8 8 8 8 8 8 . . . . . .
    . . . . 8 . 8 8 . 8 . . . . . .
    . . . . . . 8 8 . . . . . . . .
    . . . . . . 8 8 . . . . . . . .
    . . . . . 8 8 8 8 . . . . . . .
    . . . . . 8 . . 8 . . . . . . .
    . . . . . 8 . . 8 . . . . . . .
    . . . . . 8 . . 8 . . . . . . .
    . . . . f f . . f f . . . . . .
"""), SpriteKind.player)

controller.move_sprite(my_sprite, 100, 0)
my_sprite.ay = 400
my_sprite.set_stay_in_screen(True)
scene.set_background_color(9)

def on_event_pressed_A():
    if my_sprite.y >= 110:
        my_sprite.vy = -180

def on_event_pressed_B():
    controller.move_sprite(my_sprite, 150, 0)
    pause(3000)
    controller.move_sprite(my_sprite, 100, 0)

controller.A.on_event(ControllerButtonEvent.PRESSED, on_event_pressed_A)
controller.B.on_event(ControllerButtonEvent.PRESSED, on_event_pressed_B)
