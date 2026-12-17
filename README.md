# DBDECK
<img width="1366" height="555" alt="image" src="https://github.com/user-attachments/assets/1d1e6636-7022-41c1-aa32-11ab3f7a41f9" />


DBDECK is my custom macropad built to make  laptop shortcuts easier and boost my daily productivity, and double as a satisfying desk fidget toy lol! all while teaching me CAD and PCB design from scratch.

## Keymap & Controls

| Control | Action | Shortcut / Mode |
| --- | --- | --- |
| SW1 | Copy | `Ctrl+C` |
| SW2 | Paste | `Ctrl+V` |
| SW3 | Undo | `Ctrl+Z` |
| SW4 | Screenshot | `Win+Shift+S` |
| SW5 | File Explorer | `Win+E` |
| SW6 | Mute | Mute key |
| Encoder 1 (SW7) | Volume | Up / Down |
| Encoder 2 (SW8) | RGB Brightness | Up / Down |



## components 
i) 1 Seeed Studio XIAO RP2040 (U1) — microcontroller

ii) 6 Cherry MX mechanical switches 

iii) 2EC11 20 mm vertical rotary encoders

iv) 2 SK6812 MINI (3535 4-pin) RGB LEDs 


## CAD
the design i went with was  minimalist and compact with a mid profile body only 14mm thick, and only 2 parts the top and the bottom case


<img width="632" height="516" alt="image" src="https://github.com/user-attachments/assets/e9b4dc07-5f0e-4839-bf32-814b222937fe" />
<img width="610" height="526" alt="image" src="https://github.com/user-attachments/assets/50c2dfeb-d2ec-4129-8053-f0166446978a" />

## PCB 
Designed in KiCad as a 62 × 63 mm, 2-layer, 1.6 mm FR-4 board.
and wired the switches directly to the xiao pins 

<img width="920" height="768" alt="image" src="https://github.com/user-attachments/assets/27a91d57-46c7-41fc-9c66-f4b75596ad31" />
<img width="1260" height="768" alt="image" src="https://github.com/user-attachments/assets/095a1894-a725-428c-a9a9-a633dae1bac8" />


## firmware 
DBDECK runs KMK (CircuitPython) in main.py. Its simple and supports everything on dbdeck

## BOM 
All the parts and pricing ($47.52 total incl shipping) in [BOM.csv](https://github.com/MRDARROT/DBDECK/blob/main/BOM.csv)

### AI Disclosure:
I used AI as a helper not as the designer. It helped me debug KiCad and
Fusion errors and find menus and settings when I was starting out. for the
KMK firmware, I wrote the keys RGB and overall structure myself then used
Gemini to check for typos like capitalisation and syntax  and to help me
fix the rotary encoder setup, including a missing MediaKeys extension.
The CAD and PCB were designed by me.



