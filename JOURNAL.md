---
title: "DBDECK"
github: "https://github.com/MRDARROT/DBDECK"
description: "DBDECK is my custom macropad built to make laptop shortcuts easier and boost my daily productivity, and double as a satisfying desk fidget toy lol! all while teaching me CAD and PCB design from scratch.."
created_at: "2026-12-03"
total_time: "12h 18m"
---

# December 3, 2026: Setting up [Kicad ]and [OPL kicad library]
<!-- fabricate:entry 4571 -->

I installed KiCad 10.0 on Windows, created my Hackpad project, and downloaded the Seed Studio OPL KiCad Library to get the XIAO microcontroller symbols with the help of a youtube tutorial .I encountered a minimal issue where the . kicad_sym file was hidden.  I copied the file path from File Explorer and pasted it into the library table instead. Then I confirmed the library in the editor and I think Im set up to start my learn as you go project. internet was slow so it kinda increased my time 

![](https://fabricate.hackclub-assets.com/6dc721a456f85203c2fb14bb313186808366b07097266db2c94464de2f485ca1/image-png/image.png)

![](https://fabricate.hackclub-assets.com/c216e6afc3df8ddfeef50950a5451c25e9be31dbfa0040b8537508c1c196b667/image-png/image.png)

**Total time spent: 24m**

# December 4, 2026: Wired & Routed My 4-Key Practice Hackpad PCB
<!-- fabricate:entry 4636 -->

I completed the schematic and PCB routing for my 4-key practice Hackpad in KiCad and fixed some errors on the board After setting up the OPL XIAO footprints in .pretty folder, I placed and wired the XIAO RP2040, four mechanical switches, and two SK6812 RGB LEDs. I ran into a few DRC errors from placing text on the copper layer and a disconnected GND jump, which I fixed by moving 'BY DARROT' to F.Silkscreen and using two vias to route cleanly on the underside and had  0 DRC errors

![](https://fabricate.hackclub-assets.com/9857df7e14be1df41c9d37d2707e1935315bb5a3bf947ea443ada0a07b5e94d9/image-png/image.png)

![](https://fabricate.hackclub-assets.com/4b85033e14c07292686edea7adbc040e6e530b33f53380058e535f19e849b710/image-png/image.png)

![](https://fabricate.hackclub-assets.com/f08f2806fd8d103b540416edfdeb2af20d9dbc417f4bf270af7af552980d385f/image-png/image.png)

**Total time spent: 1h 42m**

# December 6, 2026: Designed and routed my own board after the practice board
<!-- fabricate:entry 4891 -->

I did the official design for my project and droped out oled display,added 2 rotary encoders and 2 more switches. i duplicated my practice project so I wouldn't start from scratch and had little bugs only warnings which i searched and hope i can trust that i can ignore them.Then one big thing i noticed is my main board the xiao is on smd instead of dip and that would be rough when soldering as a beginner so i quickly changed that and had not found errors after googling for help using  and i used the symbol editor and now everything is alright im verry happy about how it came out 
![](https://fabricate.hackclub-assets.com/3afc18d777ea97341bfcc960f9d1953c4a822c1ffeef517778093b7dac43d878/image-png/image.png)
![](https://fabricate.hackclub-assets.com/6f64a72c6e6573ef6a581537a090f6fca181bf7638af51cc4ea640ce83bb2623/image-png/image.png)
![](https://fabricate.hackclub-assets.com/f32eb1c605562063b6e6bfe3e6f307041447d56b232f6daff4fcb234d553f69e/image-png/image.png)

**Total time spent: 3h 42m**

# December 7, 2026: designed the case for the project
<!-- fabricate:entry 5063 -->

I designed the base and the walls of my DBDECK and went with a minimalist sort of style. The software was kinda hard to get used to especially the grid and 3d feel and wierdness  plus the middle mouse button for moving .When i did the first model i encountered an issue with the distance from the base and the pins at the bottom of each component and quickly solved that by using the extrude thing and - and fixed it partially but i dont think u would leave pins 3mm long lol. Everything went really well when i followed my own designing experience  rather than a tutorial because mine was 100x easier and guess what? the board entered the case first time (without minding the bottom pins) and realy rewarded me for measuring and stuff.Now im left with the top and the hole for the xiao usb which i will do later but its quite simple.

![](https://fabricate.hackclub-assets.com/e88b903acc18132f1a618719e447d861265abf2f3a09f6981d2a10fb3c98152b/image-png/image.png)
![](https://fabricate.hackclub-assets.com/30227f20f08596511c061f0c723e43ee3831f613e882dd9cc878245897673618/image-png/image.png)
![](https://fabricate.hackclub-assets.com/559e575f7667c62c3bebc68e0d4a8d253870cd273296a62ea7efee9d2f5b671b/image-png/image.png)

**Total time spent: 2h**

# December 8, 2026: Finished the case
<!-- fabricate:entry 5195 -->

Today I finished my 3D case and Top Plate in Fusion 360 for my DBDECK , and ran into  a few troubleshooting moments along the way.  I realized my Bottom Case walls were too tall and partially hiding the keycaps so I measured the rotary encoder housings and shaved the rim down with a bit of extra tolerance for 3D printing  While building the Top Plate, Fusion auto-projected all the PCB drill holes onto my lid and left a 0.5 mm gap separating the outer rim from the middle plate , which I fixed by clearing the broken timeline feature and cleaning up the unwanted pinholes directly on the 3D body before positioning the lid  on top as a separate removable piece. Finally, I noticed my 3D keycaps were sitting too low on the switch stems in KiCad, so I raised their Z offset, and also made a cut out for the usb port. 
![](https://fabricate.hackclub-assets.com/874932b88ad347c84702d99a3acb4c05075b3cdbb90e324d20de3cad7cdd940f/image-png/image.png)
![](https://fabricate.hackclub-assets.com/39086ea4b16383bda9b58871190d5e0c46ddf67fa37773de018ee4b79dd325bb/image-png/image.png)
![](https://fabricate.hackclub-assets.com/598334fd4d5afceb7eff8c05b0d6542a2755927323a48eb4915dd6bf66e1c3c4/image-png/image.png)

**Total time spent: 1h 12m**

# December 9, 2026: polished abit and fixed the case
<!-- fabricate:entry 5663 -->

![](https://fabricate.hackclub-assets.com/73dddf2cc366fc59280f2dcd7d7d103595ae85b611799a6b0df7a2991b0041a8/image-png/image.png)
![](https://fabricate.hackclub-assets.com/3c17452555fac268f081130c95825cb7c93622fa22ed1dd55a110d8e5cf6a220/image-png/image.png)
![](https://fabricate.hackclub-assets.com/2f73a4e088872f166de0158ae24836a4ec4f63d343d2149d2314dd62e3ee0287/image-png/image.png)

i updated dbdeck case in fusion to give it a lower profile by reducing the bottom thickness and trimming down the top rim height which was also causing a huge hazard to the keycaps when i place them they might not have space to move downward also this led to me making a cutout around the encoders so they arent blocked. i hesitated because i thought it would look ugly but did it anyway after seeing someone do it in the project gallery also i made a  pill shaped cutout on the 2 rgb leds on the front which im gonna cover with some tape and added some paint at least

**Total time spent: 30m**

# December 10, 2026: POLISHED AND DID THE FINAL DESIGN OF THE CASE
<!-- fabricate:entry 5734 -->

i noticed that the distance between the top plate and the switch caps was a huge issue again and this time i had to reduce the height again by 2mm and gott what i was looking for i also filleted the corners to give it a good look and trimmed the usb port because i noticed that my usbc cables will no longeer fit after i reduced the height . i smoothened the corners so its uniform all over also the led cutout over the xiao led . and also made the logo engraved smaller it was clipping over the rotary hole 

![](https://fabricate.hackclub-assets.com/94e1792cdf0cb9c8bf2cea814e1f4b1cba777c449e38ca6f32d539dac0884eac/image-png/image.png)
![](https://fabricate.hackclub-assets.com/45130316016a2d1810e2b5044cfa92377b542613ff441896b2e787bde4cb6600/image-png/image.png)
![](https://fabricate.hackclub-assets.com/9305d9202fd5552c04e64ce2e12a3f242930bf63e7d086549de679b005e8123e/image-png/image.png)

**Total time spent: 30m**

# December 11, 2026: Finished preparing the files and setting up github repo
<!-- fabricate:entry 5946 -->

i exported the dbdeck project files : cad pcb and stepetc onto git hub in which i hadent had befor and set it up recentlly.im only left with the firmware and doing the read me etc before i sanity check and finally ship 

![](https://fabricate.hackclub-assets.com/94104ad5c2f14a0af26dd669cd7e2fe32485e0a21ef8a27d64d91b14f94bfe48/image-png/image.png)
![](https://fabricate.hackclub-assets.com/57e2a74f24b8d4c3b114049060c98efa6642788a40136d648166ba284a38ca20/image-png/image.png)

**Total time spent: 12m**

# December 12, 2026: Researched cheapest component sources and did the bom
<!-- fabricate:entry 6079 -->

i checked jlpcb for the quote on my board and things were going well till i saw the shipping and turns out i just had to save a different option for shipping it was too expensive before 40 dollars and now total is 12 dollars and something and that is it for jlpcb then next i went to aliexpress to find the other parts i was glad that i found all of them at a reasonable price and remembered that u can make it cheaper by going to lcsc.com and adding the parts to ur jlpcb order then u get 0 extra shipping but it backfired and i just went back to aliexpress and got everything i need on on a separate chrome tab  then i finished the bom and exported it to github and now i still need to do the firmaware 
![](https://fabricate.hackclub-assets.com/b277714d2f12237cdf97b97f1a238f6b401d7685a05da1c0568e71bf64f1993c/image-png/image.png)



![](https://fabricate.hackclub-assets.com/c2f785da993ed51f0a0797a1bd79706c0e0b362d19ad858be06f9318c482c4c2/image-png/image.png)

**Total time spent: 24m**

# December 15, 2026: did the firmware
<!-- fabricate:entry 6425 -->

i wrote the firmware using kmk/circuit python for this macropad and begun by learning how the kmk code works 2 days before then i started with the keys only because it was the easiest starting point and easy to remember and understand then i moved to the rgb neopixel and encoders which was kinda complicated lol so i reduced the number of functions the knobs do from play pause next track etc to only volume cause i dont even use spotify and the other rotary is for rgb brightness i figured i can make the code simpler by using KMK's built-in functions esp for the rotary and leds Instead of writing custom layer color code and at the end i pasted it in gemini to check for errors and yep there were so many typos ESPECIALLY case sensitive parts such as keyscanner instead of KeyScanner and i changed all of them and it was ok for the typos but the rotary encoder part realy jiggled my brain and i ended up having to get help from an ai cz i didnt reeealy focus much on this part when reading  and it turns out i didnt have this specific line keyboard.extensions.append(MediaKeys()) which would make my volume input not do anything  and finally i finished.I had removed layers cz i wanted it to be simple and i will add that later when i become a pro level coder and need a million shortcuts then i pushed it to git hub and thats it 

![](https://fabricate.hackclub-assets.com/3c01209d4d00e893269139e8b4282180a8a5dddebc94fe1cd8e9b9b9b3c6751f/image-png/image.png)

![](https://fabricate.hackclub-assets.com/e778a840fc65c50eff566977030018718aa24754e98c969a1d0653f4ea37df46/image-png/image.png)

**Total time spent: 1h 24m**

# December 17, 2026: Added keymap to README, updated STEP with knobs, fixed F3Z
<!-- fabricate:entry 6687 -->

I added a Keymap & Controls table to README.md listing every key and knob action . I also saved and re-exported DBDECK (Assembly).step with both rotary knobs included and DBDECK (Assembly).f3z, tested uploading and opening it in Fusion 360 test folder to confirm all linked parts and both knobs load and replaced both files in CAD on git hub

![](https://fabricate.hackclub-assets.com/dcf8b640741c592fce8d31486c740560eef153a70ed0ced577c40b10d3856aec/image-png/image.png)
![](https://fabricate.hackclub-assets.com/3b3cde14f20257382f03f7ee8390ed288f6a9aaf80b983ea91872797df736d38/image-png/image.png)

**Total time spent: 12m**

# December 25, 2026: rechecked the drill files
<!-- fabricate:entry 7736 -->

Went to ki cad to get the drill files of the pcb since i thought somehow i hadnt uploaded them then i generated the 2 drill files and before i exported into git hub i checked the original files i exported and found out they were there. So im guessing the reviewer somehow missed them or it was the naming? so i just uploaded the 2 files so the reviewer sees them and the check passes. WHEN I STARTED THIS PROJECT IT WAS ORIGINALLY NAMED MY FIRST HACKPAD PROJECT THEN I RENAMED IT TO DBDCK
![](https://fabricate.hackclub-assets.com/fe9673869213532338373e0791bf8a6c41553d546dfe8ef65841b7b273166312/image-png/image.png)
![](https://fabricate.hackclub-assets.com/4d4ce538d95ac8e47d92e982fff1270029ae0f49b6c6feedfc17d95abede8ea8/image-png/image.png)

**Total time spent: 6m**
