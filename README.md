[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/iqbalbeladaz/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/iqbalbeladaz/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

My entry for the make.fun bounty `news-image-20261203` ("Sum up
3 December's world news in one image", $100 pool shared by the top 50).
The whole of Thursday 3 December 2026, set as a single 1024×1024
broadsheet page: a lead story, five more stories, the day in numbers,
and an "also today" band.

## How it is put together

- `generate.py` — an original Pillow renderer. It paints the page from
  nothing: a navy masthead with the date, one lead story with a drawn
  night scene of Kyiv (skyline, golden dome, drone, explosion), two
  story cards with small drawn scenes (Beijing's Great Hall at dusk,
  a satellite in low-earth orbit), two more story cards, a wide
  El Salvador card, a "day in numbers" strip, and a dark "also today"
  band of one-line briefs. Run it and it writes `entry.png`.
- `entry.png` — the finished picture, 1024×1024, regenerated
  byte-for-byte by the script above.
- `main.ts` — the program the harness runs (Node 22, standard library
  only, no network). It simply delivers the picture to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output`, and names
  any gate limit the picture is past on stderr.

## The day it covers

Six lead stories, each leading the Thursday 3 December 2026 news cycle:

1. Russian drone strikes hit the heart of Kyiv; at least 25 people are
   killed across Ukraine and more than 90 hurt. The German embassy is
   damaged and the National Opera hit — a day after the British
   ambassador's residence was struck.
2. Kim Jong Un is in Beijing on his first state visit to China; Xi
   Jinping pledges "unwavering support". Kim arrived by armoured train
   — the first North Korean state visit since 1982.
3. The Pentagon confirms China tested an orbiting kinetic weapon in
   late October, a system able to strike satellites — first reported
   by Reuters.
4. A UN Human Rights report finds reasonable grounds to believe Israel
   committed war crimes, and possibly crimes against humanity, in
   Lebanon; Hezbollah is blamed for war crimes too. 3,798 people were
   killed between March and June.
5. Police in Cape Town confirm 122 bodies recovered in a funeral-parlour
   fraud investigation; families were given wood ash instead of their
   loved ones' remains. 30 bodies identified so far.
6. A mass trial of 564 alleged Barrio 18 leaders opens in El Salvador's
   mega-prison, charged with 14,000+ crimes; 470 are in custody and
   about 90 are tried in absentia — the second mass trial this year.

The day in numbers: 25 killed across Ukraine · 564 alleged gang members
on trial · 122 bodies in the Cape Town probe · 3,798 killed in Lebanon,
March–June · 1982, the last North Korean state visit · 11 US states with
AR-15 bans at stake. Also today: the US Supreme Court is split on
AR-15 bans, Harry and Meghan are denied extra police protection, and
tributes continue for Warren Buffett, 96, and Michael Caine, 93.

Sources: BBC, Reuters, AP, OHCHR, SAPS.
