#import and from just load the programms we are using 
import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.rgb import RGB, AnimationModes
from kmk.modules.encoder import EncoderHandler




keyboard = KMKKeyboard() #makes the object / what we are refering to


# PINS just assigns names to the actual board swithces in order the way i wired it
PINS = [board.D7, board.D8, board.D9, board.D10, board.D5, board.D6]



# this is what reads the keys and recognises a press which is from 3.3v to 0 (false)
keyboard.matrix = KeysScanner(
    pins=PINS,
    value_when_pressed=False,
)





#this are our actual shortcuts eg copy or paste 
keyboard.keymap = [
    [ 
        KC.LCTL(KC.C),           # Copy 
        KC.LCTL(KC.V),           #  Paste 
        KC.LCTL(KC.Z),           #  Undo 
        KC.LGUI(KC.LSFT(KC.S)),  # screenshot 
        KC.LGUI(KC.E),           # open File Explorer 
        KC.MUTE,                 # Mute Audio
    ]
]

#sets up the 2 leds assining the pin and animation
rgb = RGB(
    pixel_pin=board.D4,
    num_pixels=2,
    animation_mode=AnimationModes.SWIRL,
)
keyboard.extensions.append(rgb)
keyboard.extensions.append(MediaKeys()) #adds volume control!!


#makes the encoder handler/reader
encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)

encoder_handler.pins = (
    (board.D0, board.D1, None),
    (board.D2, board.D3, None),
)

encoder_handler.map = [
    (
        (KC.VOLU, KC.VOLD),#volume up and down
        (KC.RGB_VAI, KC.RGB_VAD),# RBG brightnes
    ),
]

# runs the programm in a loop or continuously
if __name__ == '__main__': 
    keyboard.go()
