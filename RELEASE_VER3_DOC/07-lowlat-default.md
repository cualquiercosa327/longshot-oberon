# Low latency pacing on by default in the code (LL1D)

`RX_VK_FG_LOWLAT` (LL1) pulls the moment frame generation shows a set of frames to just after the GPU has finished it,
instead of a fixed line: 3–6 ms less hold in steady play. It only moves present times: it can't change a made frame's
pixels, and costs no memory or GPU work. 3.0 turns it on in the code (`=0` turns it off).

The shipped profiles set `RX_VK_FG_LOWLAT=0`: the tested setup kept the fixed line, which was the steadier of the two in
our runs. Set it to 1 in your profile if you prefer the lower latency.

File: `gpu/vk/vk_framegen.cpp`.
