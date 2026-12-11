---
title: "Fangs Out — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/fomw.html"]
status: draft
---

# Fangs Out — mechanics record

The main rules of the source and manual bundled in the self-extracting file distributed on the official page are connected with types; all 15 items second-read / required items confirmed. A one-on-one fighter duel in space (Java3D). Turn with roll/pitch, accelerate and side-slip with the dodge manoeuvre, and with the gyrate manoeuvre cut thrust and turn quickly while moving by inertia. Wear down the opponent's shield of 100 with 3 kinds of weapons using energy. Holding the opponent in the centre of the screen for 60 updates locks on and changes how homing weapons move. Win by bringing the shield to 0, or by having more after 124 seconds. Winning raises the level according to remaining shield and time, and the opponent gets stronger. A loss or draw is game over. There is no scoring. Read the Java source (the relevant parts of Fomw/Craft/FG116/CraftKeyOperation/ComOperation and the 3 weapons) bundled in the executable linked from the official page (LHA self-extracting, fomw_100_beta1.exe) and the bundled manual. The COM's behaviour patterns (each ptnTyp of ComOperation) and the details of the weapons' tracking calculations, 3D drawing, and running and strategy in a Java3D environment are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [java3d-1-00b1-962e5a23-standard.json](java3d-1-00b1-962e5a23-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
