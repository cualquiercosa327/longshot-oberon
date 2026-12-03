# Builder, profiles and docs for 3.0.0

**Build scripts** (`build.sh`, `build.cmd`, `ps5/win_build.py`)
- `--skip-hash-check` on by default: players with good dumps were told theirs was wrong. Both builders say so when they
  start ("not checked: this build runs with --skip-hash-check by default"). The option is still taken, it changes nothing.
- At the end, a boxed warning about the black title screen on the first start or two after the shader preparation.
- Version 3.0.0 (`VERSION` in `build.sh` and `win_build.py`).

**PREMADE-PROFILES**
- Every profile now carries every switch the tested setup sets, including the ones whose value differs from the code's
  own default (occlusion queries on, FSR frame generation, the texture and hitch values, the pipeline wait…), so nothing
  silently changes between profiles. The lines meant to be changed are marked "yours".
- New in all of them: `HOS_HANDHELD_LOD=1`, `HOS_HANDHELD_FOLIAGE=1`, `HOS_HANDHELD_FOG=1` (the game's handheld LOD start
  distance, HandheldAggressive foliage and VolumeFogResScale, used docked too), `RX_VK_MBLUR=15` (raw 30 only),
  `HOS_MENU_QUICK_MS=30`, and the shader cache lines (`RX_VK_MESH_NOCULL`, `RX_VK_TASK_NOOCCL`).
- Raw 30 profiles: `HOS_MENU_60=0`, `RX_VK_FRAMEGEN=0`. Frame generation profiles: `HOS_MENU_60=1`, `RX_VK_FRAMEGEN=1`.
- 2b and 3b draw the 3D at 0.9 (1746×982). The shipped `title/longshot_env.txt` is 3b, and `title/longshot_options.ini` is
  the tested one (frame generation on, FPS counter off).
- `RX_VK_FG_FX` isn't in any profile (it's off in the code).

**Docs**
- README: 3.0.0 numbers for the locked 30 and the 60 with frame generation, the profiles table, the black title screen,
  the glowing effects under frame generation, release zip names.
- `!READFIRST_LIMITS_REACHED.md`: the GPU time, frame generation's limits (and why rendered in-betweens and a "perfect"
  smoothed 30 don't fit), updated memory numbers.
