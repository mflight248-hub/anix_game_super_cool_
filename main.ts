let my_sprite = sprites.create(img`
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
`, SpriteKind.Player)
controller.moveSprite(my_sprite, 100, 0)
my_sprite.ay = 400
my_sprite.setStayInScreen(true)
scene.setBackgroundColor(9)
controller.A.onEvent(ControllerButtonEvent.Pressed, function on_event_pressed_A() {
    if (my_sprite.y >= 110) {
        my_sprite.vy = -180
    }
    
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function on_event_pressed_B() {
    controller.moveSprite(my_sprite, 150, 0)
    pause(3000)
    controller.moveSprite(my_sprite, 100, 0)
})
