# Overview

Non-split 3D printed Mitosis case for the Framework Wireless Touchpad Keyboard Control Board

![Photo of the keyboard on my lap](Photos/Photo.jpg)

The [Mitosis](https://www.reddit.com/r/MechanicalKeyboards/comments/66588f/wireless_split_qmk_mitosis/) is a 46-key split wireless keyboard that cleverly uses PCBs for both plate, circuitry, and battery holder for a coin cell.

I love the layout but type on my lap so I've long used a conjoined version I call Mitosis Anaphase made by handwiring with an open-sided stainless-steel sandwich case.

This is a 3D printed version that is a bit neater (fully enclosed) and lets me use it wirelessly.

# Generating STEPs

In Python, install Build123D and ocp-viewer.

Edit the battery dimensions, then run python on the .py file to generate the STEP files.

# Required parts

* 1x Framework Control Board for the wireless touchpad keyboard, part number FRAPCW0000
* 1x single cell LiPo battery, maximum 10mm thick and maximum 65mm long. I used a 3000 mAh one, but 1000 mAh would do.
* 46x keyswitches compatible with 14mm square holes.
* 46x keycaps. I use DCS R1/R3/R4 on the alphas, SA on the tall thumb keys, and G20 on the short thumb keys
* 46x 1N4148 diodes
* Magnet wire
* 1.75mm clear TPU filament for the profile indicator lights
* 10x M3 heatset inserts, 4mm long, 5mm diameter
* 2x M2 heatset inserts, 4mm long, 3.2mm diameter
* 2x M3x6mm socket cap screws to secure the battery
* 8x M3x10mm flat head (countersunk) screws to secure the bottom plate
* 2x M2x6mm socket cap screws to secure the control board

# Firmware

The firmware project is here: https://github.com/CarVac/zmk-config-fw-cb

Get the firmware files from the Github Actions.

Currently it does everything I want except I do not have the lights for the Bluetooth profiles working yet.

# Keymap

The keymap is designed specifically for use with the Dvorak keyboard layout implemented in software.

I use the massive number of thumb keys to provide direct access to a lot of useful buttons without needing to dive into layers.

I fit an entire inverted-T arrow-key layout in the right thumb cluster, and using alt-tab resembles your muscle memory in the left hand.

Arrows, printscrn, and pageup/pagedown are not designed to be reached without moving your hands, but all the rest are.
Printscrn might seem like an odd choice but I didn't have anything better to put there, honestly.

Among frequently-used thumb keys, I use space on my left thumb, so I put shift and enter on the right thumb.
Ctrl ends up on the left, making ctrl+shift usable.

On the bottom row are the Fn and Num layer keys.

I selected keycaps so that the top row can be pressed without pressing the bottom row, but they can easily be pressed simultaneously if desired for shift-number punctuation.
The low keycaps also help you line up your fingers for the arrow keys and stop you from accidentally hitting pgup/pgdn when you want to use the super key.

```
Default layer
.--------------------------------------------..--------------------------------------------.
| Q      | W      | E      | R      | T      || Y      | U      | I      | O      | P      |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| A      | S      | D      | F      | G      || J      | H      | K      | L      | ;      |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| Z      | X      | C      | V      | B      || N      | M      | ,      | .      | /      |
'--------+--------+--------+--------+--------||--------+--------+--------+--------+--------'
         | PGUP   | TAB    | LCTRL  | SPACE  || LSHIFT | ENTER  | UP     | PSCR   |
         |--------+--------+--------+--------||--------+--------+--------+--------|
         | PGDN   | LGUI   | LALT   | FN     || NUM    | LEFT   | DOWN   | RIGHT  |
         '-----------------------------------''-----------------------------------'
```

The next layer is a number layer for data entry and programming purposes (Dvorak punctuation result in parentheses).

I have all the numbers on the home row instead of in a numpad layer because 8 fingers are more than 3 fingers.
Additionally, this has some synergy with Dvorak's left hand top row punctuation; I put the arithmetic operators on the right hand top row.

The bottom row acts as the F keys, which spill into the left thumb cluster.

I also have an extra layer button for the Bluetooth commands.

```
.--------------------------------------------..--------------------------------------------.
| TAB    |   (,<) |   (.>) | - ([{) | = (]}) || ] (=+) | pad *  | pad +  | pad -  | [ (/?) |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| 1      | 2      | 3      | 4      | 5      || 6      | 7      | 8      | 9      | 0      |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| F1     | F2     | F3     | F4     | F5     || F6     | F7     | F8     | F9     | F10    |
'--------+--------+--------+--------+--------||--------+--------+--------+--------+--------'
         | F11    | F12    |        |        ||        |        |        | BT     |
         |--------+--------+--------+--------||--------+--------+--------+--------|
         |        |        |        |        ||        |        |        |        |
         '-----------------------------------''-----------------------------------'
```

The function layer provides miscellaneous additional punctuation, navigation, and mouse keys. Dvorak punctuation changes in parentheses.

Generally punctuation is located near where it would be on a standard keyboard (with Dvorak).

ESDF and home row mouse buttons mean I don't have to move my hands at all. QMK's mouse inputs kinda suck but ZMK does it much more smoothly.

The bottom row on the left is media controls.

Surprisingly, I relegate backspace/delete/insert to this layer on the bottom row of the right hand.

Backspacing and deleting is one hand so it's not actually a chore at all. I used to have Backspace where Printscrn is now, and I hated reaching for it.

```
.--------------------------------------------..--------------------------------------------.
| `      |        | MS_U   |        |        || WH_U   | WH_L   | BTN3   | WH_R   | [ (/?) |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| ESC    | MS_L   | MS_D   | MS_R   |        || WH_D   | BTN1   | BTN2   |        | ' (-_) |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| APP    | MPRV   | MPLY   | MSTP   | MNXT   ||        | BSPC   | DEL    | INS    | \      |
'--------+--------+--------+--------+--------||--------+--------+--------+--------+--------'
         | VOLU   |        |        |        ||        |        | PGUP   |        |
         |--------+--------+--------+--------||--------+--------+--------+--------|
         | VOLD   |        |        |        ||        | HOME   | PGDN   | END    |
         '-----------------------------------''-----------------------------------'
```

The last layer is the Bluetooth settings. You get to this by holding first num, then printscrn.

The left hand selects Bluetooth profiles, and the CLEAR command on the right hand wipes the current profile and begins pairing.
```
.--------------------------------------------..--------------------------------------------.
|        |        |        |        |        ||        |        |        |        |        |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
| BT 1   | BT 2   | BT 3   | BT 4   |        ||        | CLEAR  |        |        |        |
|--------+--------+--------+--------+--------||--------+--------+--------+--------+--------|
|        |        |        |        |        ||        |        |        |        |        |
'--------+--------+--------+--------+--------||--------+--------+--------+--------+--------'
         |        |        |        |        ||        |        |        |        |
         |--------+--------+--------+--------||--------+--------+--------+--------|
         |        |        |        |        ||        |        |        |        |
         '-----------------------------------''-----------------------------------'
```
