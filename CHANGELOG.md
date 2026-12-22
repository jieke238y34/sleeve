# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.3.5] - 2026-12-22

### Added

- **Release year**: read from the tags (`date`, `year` or `originaldate`) when the library is scanned, editable from
  Edit Tags, and usable in smart playlists as an exact year, a range (two "Release year" lines), or a decade.

### Fixed

- **Sleeve no longer breaks when the system Python is upgraded** (Fedora 44 to 45 took Python from 3.14 to 3.15, and the
  menu entry then did nothing). The menu entry now starts Sleeve through a small launcher that notices the environment
  can no longer run it and rebuilds it once with `install.sh`, keeping the checkout it was installed from. Run
  `./install.sh` once to get the launcher; after that no reinstall is needed after a Python upgrade.

## [0.3.4] - 2026-11-18

### Added

- **Sleep timer**: right-click either play button for Sleep in 15, 30 or 45 minutes, 1 or 2 hours, or at the end of
  this song. A timed sleep fades out over its last half minute, the end of a song over its last ten seconds, then the
  music pauses and the level is put back for the next play (the volume slider is not touched). A countdown sits at the
  bottom right; click it to cancel or add 15 minutes.
- **Lyrics timing nudge**: when synced lyrics come early or late, Earlier and Later under the lyrics move
  them a quarter second at a time for that song (Reset puts it back). Kept in Sleeve's own file; the .lrc is untouched.
- **Smart playlists**: playlists that fill themselves from rules you write. **✦ Smart playlist…** on the Playlists page
  opens the editor: lines that read like a sentence (Genre folder is one of Rock, Pop · Times played is 0 · Length is
  under 4 min), all or any of them, a sort (random, most played, newest added, ...) and a limit in songs or minutes,
  with a live count and the first songs as you build. Rules can use tags, length, format and lossless, bitrate,
  plays, last and first played, date added, stashed, lyrics and the alphabet. Six ready-made rules to start from
  (Forgotten favourites, New and unheard, One hour of Japanese, Russian mix, Lossless only, Short and sweet).
  **More like this…** on any song starts one from it. They update themselves, random ones are dealt again each time,
  and they live in Sleeve's own `smart-playlists.json` (copy one to your playlists to freeze it as a file).
  Two switches per rule: **Skip songs played today**, and **Keep going when the queue runs out** (played from that
  playlist, the queue is topped up from the rule, like a radio). The six built-in lists offer **Make an editable copy…**
  (so Recently added can be 14 days instead of 30).
- **Ctrl+K goes anywhere**: pages (the hidden Library too), each Settings section, every playlist (Stashed Songs and
  the other lists that fill themselves included) and each genre folder, under Go to; Enter opens them. Stashed Songs,
  the lists that fill themselves and the Spotify playlists can also be played from Ctrl+K now.
- **Search other alphabets in English letters**: "sudno boris ryzhy" finds Судно (Борис Рыжий), "ragutorein" finds
  ラグトレイン, "gangnam" finds 강남스타일, "takahashi yoko" finds 高橋 洋子. Cyrillic, Japanese kana and Korean are spelled out
  by Sleeve itself; kanji are read by pykakasi (a new dependency) in a short separate process, once per title, so its
  dictionary never stays in memory. Common spelling differences meet (Ryzhiy, Ryzhii, Ryzhy; Yuri, Iuri, Juri).
- **Typo-tolerant search**: when nothing matches as typed, the Library search and Ctrl+K show the songs a typo away
  ("beatls", "arcitc monkeys"); Ctrl+K says when it does. Exact matches are unchanged, and short words stay exact.
- **Undo for Clear** in the queue: for ten seconds an Undo button at the bottom right puts the queue back, around the
  song that is playing (nothing stops or restarts).

### Changed

- **Waveform bar**: the played part moves smoothly through each bar, pointing at it shows the time there and lights
  what a click would skip, and a new song's shape grows in instead of snapping in.
- **Less memory**: on a 7,049-song library the most Sleeve used while browsing every page and skipping songs went from
  749 MB to about 460 MB. Covers are kept at the size the screen needs instead of a fixed 2x size (and grow on a
  sharper screen), the album grid keeps fewer covers, the cover caches are smaller, and memory Sleeve frees is given
  back to the system after a song change or a long scroll.
- **Less CPU while playing** (about half): the waveform is drawn once and then revealed, and the look for a download
  started elsewhere runs every 15 s instead of 3 s unless the Downloads page is open.

### Fixed

- Quitting could crash: the window was left for Python's shutdown, and Qt kept sending it events after Python let go.

## [0.3.3] - 2026-11-17

### Changed

- **Playlists first.** Stashed Songs, All songs, Recently played, Recently added, Most played and Never played are now
  **playlists** that fill themselves, the first covers on the Playlists page. They cannot be changed, can be given a cover
  and title colour, and **Copy to my playlists** turns any of them into a playlist of your own. Playing All songs or
  Stashed Songs from a cover or by double-click still starts in a fresh random order.
- The **Library page is hidden by default** and Sleeve starts on Playlists. Settings > Look has **Show the Library page**
  to bring it back; with it off, an artist or album link still opens the Library while you use it. The Library keeps All
  songs and the genre folders.
- The **play button is a moon, not a record player**: a dark disc with the lit part in cream that waxes from new to full
  as the song goes, so it also shows how far along you are. It is at full strength while playing and dimmed when paused
  (no play triangle or pause bars), and it follows the seek bar as you drag it. On the player bar, Now Playing and the
  mini player. It only animates the change between playing and paused.

### Fixed

- Playlist covers: a playlist whose first songs share an album could end up with the generated letter instead of its
  cover when the decode landed after the first look. The cover is now picked up when it arrives.
- Now Playing: with the player bar under the pages, the album art sat left of the bar's buttons whenever only one side
  panel was open; it is now centered over them.
- Settings: the *Play through* drop-down is no longer squeezed in the smallest window.
- Now Playing: a very long title, artist or album with no spaces (a URL, `snake_case_words`) now wraps instead of running
  past its label, silly lengths are cut with an … (the full text stays in the tooltip), and on a small window the words
  can no longer push the round buttons off the page.
- Now Playing: the album and the file details (format, sample rate, levelling) are two separate lines. Only the album
  underlines and opens the album; the details are plain text with their own hover label.

## [0.3.2] - 2026-11-02

### Added

- **Sound label setting** (Settings > Advanced > Sound server): leave out the `media.role=music` label Sleeve puts on its
  sound streams. WirePlumber remembers a stream's volume per label, so other apps that say "music" could come up at
  Sleeve's volume. On by default (Maid BT and WirePlumber rules match it); takes effect the next time Sleeve starts.
- **Pick up a song** (Ctrl+G, in the queue): the arrow keys then carry the song instead of moving the selector, Home and End
  send it to the ends, and Enter, Esc or Ctrl+G puts it down. The row wears the accent colour while it is held.
- **Queue keys**: **Enter** plays the selected song in the queue, and **Esc** unselects it (both can be changed in Settings >
  Shortcuts). Esc still leaves fullscreen everywhere else.
- **Lyrics in the album view**: while a song of the open album plays, the line being sung shows under the buttons with the
  line before and the one after it (in the accent colour when *Colour the song title* is on). Settings > Look has a switch,
  *Show the line being sung in the album view*, to opt out; it is on by default.
- **Keep the player bar on Now Playing** (Settings > Look): the bar normally folds away there by itself and the waveform strip
  stands in; with the switch on, the bar stays. Off by default, so nothing changes unless you turn it on.

### Changed

- Settings is one centred column, so the page wastes no space, and its status lines are read-only.
- Each file's cover is decoded once and shared by every list, instead of once per list.

### Fixed

- **The queue follows the selector**: moving the selection with the arrow keys, or carrying a song, scrolls the Now
  Playing queue so the selected song is never lost off the edge.
- **The selector is left where you put it**: when the next song starts by itself while you are moving about in the queue,
  your selection no longer jumps to the song that is playing. Any key that moves the selector (typing a letter to jump,
  for example) also scrolls the queue to it.
- **The 5-point gradient stays five points on a black cover**: in the accent-following mode it fell back to three colours
  after the black-cover fix.
- **The tooltip switch can be found**: Settings > Look now says *Show tooltips on hover*, so searching for "tooltips"
  finds it (it said "hover tips"). Switching it off hides every tip.
- **A queue of a whole library no longer eats memory**: the queue decoded a cover for every row, one after another, and
  kept them all, so with a big library queued Sleeve kept working and growing for as long as Now Playing was open. It now
  loads the covers of the rows in view, a margin around them and the playing song, follows the scrolling, and keeps the
  icon cache to its limit. Queuing 5,000 songs: 41 covers planned instead of 5,011, and memory stays flat instead of
  growing about 70 MB a minute.
- **The transport buttons paint in the accent ink again**: a merge had left the play button with no icon at all and a name
  that flipped between Play and Pause. The icons are painted again (white ink on a black accent), the play button hovers
  in the accent instead of a fixed creme, and the name is the stable "Play / pause".
- **Settings the overnight merges dropped persist again**: `mini_player`, `album_lyrics` and `keep_bar_on_np` had fallen
  out of the setting allow-list, so their toggles never survived a restart.
- **`sleeve --update` ends with the same sentence the Updates page shows**, and a development copy that is newer than
  every published release still takes the newest code on the main branch.

## [0.3.1] - 2026-11-02

### Added

- **Settings sections fold**: click a heading (Sound, Theme, Look, Advanced...) to close or open it, and Sleeve remembers.
  The rarely used ones (Advanced, Startup, Listening, Updates) start closed, so the page is much shorter. Searching opens
  every section it finds something in, and the jump chips open the section they go to.
- **Smart folders** in the Library list: *Recently added* (files from the last 30 days, newest first), *Never played* and
  *Most played* (from your listening history, which needs "Remember what I listen to"). They fill themselves, show how
  many songs they hold, and change nothing on disk.
- **Click an artist or an album name** (on Now Playing, or the artist in the player bar) to see all their songs in the
  Library. A chip beside the filter says what is shown (`Artist: Kendrick Lamar ✕`) and takes you back; picking a folder
  also leaves it. Right-click a song in the Library or the queue for *All songs by…* and *The album…*. A tag holding
  several artists asks which one.
- Settings > Look: **colour the song title with the accent** on Now Playing (off by default). The queue heading no longer says
  "Playlist" or "Album" when it has no name to show.
- **Listening page says what is an estimate**: plays recorded before 30 Oct 2026 count as 30 seconds each (the time was not
  measured yet), and the page now says how many of the plays that is.
- **Library order** (Settings > Listening): the library list can be shuffled instead of sorted, at every start, once a day or
  once a week, so playing from the top does not favour the same songs and your listening history stays even. The order
  holds steady between changes; clicking a column header sorts as usual.
- **Crossfade** (Settings > Sound): 0 to 12 seconds during which the end of a song fades out as the next one fades in. It
  needs gapless playback and only applies when a song ends by itself; a short song gives at most a third of itself.
- **Lyrics on the fullscreen cover**: the line being sung, with the one before and the one after it, under the title.
- **Find lyrics online** on Now Playing when a song has none: it asks first, then tries LRCLIB, Netease, Kugou, Genius and
  lyrics.ovh, and keeps the answer next to the song as a `.lrc` or `.txt` file (never replacing one that is there).
- **Turn up quiet songs** (Settings > Sound): how many dB, 0 to 12 (6 by default), a quiet song may be turned up when songs are
  played at the same volume.
- **Settings are more compact**: less space between rows, hints and sections, so about 15% less scrolling.
- **Shortcuts you can change** (Settings > Shortcuts): every key has a box to press a new one in, plus *Reset* and *No
  key*. A key another action already has is taken from it, and the status bar says so. New: **Delete** removes the selected
  song from the queue (the file stays).
- **Reorder the queue**: drag a song to a new place in the Now Playing queue, or right-click it for *Play next*, *Move up*
  and *Move down*, or select a song and press **Alt+Up / Alt+Down**; the menu also has *Move to top* and *Move to
  bottom*. The song stays selected and in view, and the song that is playing keeps playing.
- **ReplayGain switch and gain readout**: Settings > Sound has *Use the ReplayGain tags in my files*; off, the tags are
  ignored and Sleeve measures the songs itself (needs ffmpeg). Now Playing shows the levelling a song gets, for example
  `FLAC · 96 kHz · 24-bit · lossless · levelling −3.2 dB`.
- **Command line page** in the user guide ([docs/guide/11-command-line.md](docs/guide/11-command-line.md)): every `sleeve`
  option, the exit codes, and how to bind play, pause, next and previous to keys.
- **Queue commands everywhere**: right-click a song in a playlist, an album's track list or a Ctrl+K result for
  *Play now*, *Play next* and *Add to queue* (the Library and the queue had them already). On an album, a track takes
  the rest of the album with it, as a double-click does.
- Settings > Look: a switch to **hide the hover tips** (the small labels on buttons).
- Maid BT: when `maid-watcher` is installed, one line under the earbuds buttons shows the connection, the battery and
  the Bluetooth codec. The codec is always called lossy; Sleeve never claims a bit-perfect Bluetooth path.
- **Black** is an accent colour (and a custom accent may be as dark as you like). Text and icons on an accent surface turn
  white when the accent is dark; where the accent is drawn straight on the window (sliders, switch labels, icons) a black
  accent is shown as a light neutral so it never disappears.

### Changed

- **Any colour is allowed.** The theme maker, the playlist title colour and the accent no longer refuse or ignore a
  colour for being hard to read. Sleeve only warns that some details may be hidden, and applies it.
- Settings: backup, your files and the connections (APIs, Discord, Last.fm, Navidrome) now sit together under one
  **Advanced** heading.
- **The window steps aside for games**: while it is minimised or hidden, Sleeve stops loading row covers, redrawing
  Settings > APIs and sweeping loudness over the library. Music, scrobbles and the Discord status carry on, and
  everything resumes when the window comes back.
- Accounts and settings stay private: `settings.json` and the Last.fm file are made readable by you only, even over an
  older or looser file or an interrupted save.

### Fixed

- **A white accent stays white**: the play button (and the other accent buttons) turned a fixed creme when the pointer was
  over them, and the accent for a grey cover and the *Pearl* colour were a warm off-white. Hover is now worked out from
  the accent, and both are a true white.
- **A black cover no longer tints the window green** (or any other faint hue): the backdrop for a black cover is a plain
  near-black, as the accent already was.
- **Your own themes are kept, not replaced**: making a new theme used to overwrite the last one, so *Edit my theme* only
  ever showed the newest. Settings > Theme now has **New theme…** (adds one) and **Edit this theme…** (changes or removes
  the one shown), and all of them are in the picker (up to 12). A theme from an older version moves over by itself.
- **Picking an accent now wins over “Match the colours of the song”** (which is turned off for you, with a note), so
  choosing Black, or any colour, no longer appears to do nothing while a song is playing.
- A black cover (such as *meet the grahams*) no longer makes the accent green from its faint colour noise: it gives a
  black accent. Grey and white covers still give a soft white.
- `install.sh` no longer stops when a KDE tool it asks for the log (Plasma, Frameworks, Qt versions) is missing.
- The updater tests no longer depend on which version the app is (they broke when 0.3.0 was cut).

## [0.3.0] - 2026-11-01

*A new sleeve, same material.* A new look and layout, with your music, stash, history and settings carried over untouched.

Releases stay stable-only: a build is published when it is ready, not per commit.

### Added

- More audio formats are found in the library: AIFF, APE, WavPack, TTA, DSF and DFF (DSD) next to MP3, M4A (AAC and
  ALAC), FLAC, Ogg, Opus and WAV. They are read with their tags, sample rate and bit depth.
- Now Playing says what the file really is: `FLAC · 96 kHz · 24-bit · lossless`, `MP3 · 44.1 kHz · lossy`, and for DSD
  `DSD64 · 2.822 MHz · played as PCM · lossless`. Sleeve plays through FFmpeg, which decodes to PCM first, so it never
  claims a bit-perfect or native DSD path it does not have.
- Settings > Discord says what is missing when the album cover does not show: no album name, still looking it up,
  no match on MusicBrainz, or found and sent (then it is Discord that could not fetch the picture).
- **Navidrome** (a new page and Settings > Navidrome): connect to a Navidrome or other Subsonic server, search it, open
  albums and stream songs. Your password is turned into a login token on this computer and not kept. Covers from the
  server show as small pictures, and **Save to library** downloads the selected songs or albums into your music folder
  under Navidrome (artist and album folders; files already there are skipped).
- Settings > **APIs**: every outside service Sleeve can talk to (Discord, Last.fm, Navidrome, MusicBrainz and the Cover
  Art Archive, GitHub updates, dl.py) with whether it is on, what is sent and where. No passwords or keys are shown,
  and a button copies the list.
- Settings > Listening: **Clear cached artwork** forgets the cover addresses looked up online.
- Seven more themes come with Sleeve, next to Dusk: Frog, Midnight, Sakura, Ocean, Ember, Graphite and Sunset. Each
  keeps its own colours and background whatever is playing, and a test checks every one is readable.
- A **5-point background gradient** (Settings > Look > My own background): five colours from the top left corner to
  the bottom right replace the background that follows the cover. Your own themes can use one too, and the older
  3-colour backdrops fade into it.
- The 5-point gradient follows the accent colour (a gradient in its hue that moves when the accent does); turn off
  *Follow the accent colour* to pick the five yourself. Any theme, your own included, brings its own background instead.
- The theme creator can **sync** parts of your theme: the quiet text follows the text colour, the background gradient
  follows the accent, and the accent follows the colours of the playing song.
- The Library folder list shows how many songs each entry has, including **Stashed Songs** and Recently played; the
  stashed count changes as you stash and unstash.
- The playlist and lyrics buttons under the album art sit on the side of the panel they open, wherever you put it.
- **Waveform seek**: while the player bar is hidden, a strip under the page shows the song as a waveform with the played
  part in the accent colour; click or drag on it to seek. It is worked out in the background with ffmpeg, once per song.
- Now Playing: the album art and the words under it start level with the top of the panel beside them, instead of
  floating lower.
- The album art of the song playing now sits in the empty space under the sidebar's page list (as big as fits, up to
  260 px), and the player bar's left block is all the song: more room for its name, in bold, with the artist under it in
  the quiet colour.
- Settings: every service's keys, secrets and passwords are now under **APIs**, below the list of connections:
  Discord (Application ID), Last.fm (API key and shared secret) and Navidrome (server, user, password). The Navidrome
  page moved to just below Downloads in the sidebar.
- Now Playing: put the playlist and the lyrics on the left or the right (Settings > Look), or both on one side.
- **Hide player** (bottom right, or Ctrl+B): one click folds the player bar away for more room, one click brings it back.
- The lyrics job (Downloads > Get lyrics) is a panel that slides out beside the download feed, with a gap between them;
  Hide slides it away and the job keeps running. It no longer opens as a separate window.
- Now Playing has **previous / play-pause / next** buttons between the song's words and the round buttons (they drop out
  when the window is too short to keep the art at 160 px). The player bar folds away by itself on that page and the
  waveform strip shows instead; *Show player* (or Ctrl+B) brings it back for the visit, and leaving the page restores
  your saved choice.
- Settings has a row of **jump chips** under the search, one per section, that scroll straight to it.
- Lyrics files: credit and boilerplate lines at the very start or end (Lyrics by, Music:, web addresses, copyright
  lines, 作词：) are no longer shown as lyrics.

- Settings > Look: **Show the small album art** can be switched off, and **Classic layout** brings back the old look (the
  player bar across the whole window with the small art at its left end).
- `install.sh` prints the KDE stack it finds (Plasma, Frameworks, Qt, KDE Connect) so install logs show what runs.

- Several artists in one tag read as a sentence where they are shown: `SBTRKT with Sampha` instead of `SBTRKT/Sampha`,
  `A, B & C` for more. Names with a short slash (AC/DC) stay whole, and the tag in the file is never changed.
- The waveform strip: **double-click** or **right-click** plays or pauses.
- Now Playing: right-click a song in the queue for **Remove from queue** (the list only; the file stays), with Stash at
  the top of the menu. A stash button replaces the expand button, and the expanded-art view is gone.
- Resource use is measured and written down in [docs/PERFORMANCE.md](docs/PERFORMANCE.md).

- Settings has an **↑ Top** button (bottom right, shown once you have scrolled down) that goes back to the top.

- Library: a **＋ Queue** button (and Shift+Enter) adds the selected songs to the end of the queue and says so; the right-click
  menu's *Add to queue* and *Play next* say so too.
- Now Playing: a **shuffle** button replaces the fullscreen button (fullscreen is still F11), and **double-clicking the album
  art** goes fullscreen. The small art under the sidebar steps aside on this page.

### Changed

- The **play button is a little record player**: a vinyl record that turns slowly while music plays, with the tonearm
  resting on it, and that stops with the arm swung away when paused (no play triangle or pause bars; it only animates while
  playing and on screen). Previous and next are painted chevrons with a fading trail. On the player bar and Now Playing.
- The player bar starts hidden on a fresh install (*Show player* or Ctrl+B brings it back).
- Resuming after a long pause no longer skips to the next song.
- The sidebar runs the whole height of the window, in one dark column behind the page list and the album art; the player
  bar sits under the pages only. Round buttons are outlined, and the Now Playing skip buttons have their own size.
- The waveform strip is back to its earlier look (peaks scaled by the loudest part, small bars, 40 px).
- The player bar's side blocks can be narrower, so the window still fits at its smallest size.
- CI: a hung job fails after 25 minutes and a test stuck for 90 seconds prints every thread's stack, so a Python 3.10
  hang names its test instead of holding the run for hours.
- Better for music in other languages: search and sorting ignore case, Latin/Greek/Cyrillic accents and full-width
  versus half-width letters (`beyonce` finds Beyoncé, `ＹＯＡＳＯＢＩ` finds YOASOBI), while Japanese voiced marks and
  Korean syllables are kept as they are. Synced and plain lyrics files saved in Shift-JIS, EUC-KR, GB18030, Windows-1251
  or UTF-16 are read correctly instead of showing garbage.

## [0.2.0] - Unreleased

Alpha, Linux. Version 0.2.0; every build also shows its build number, for example `0.2.0 · build 104 (27c3882)`.

### Added

- Lyrics have a window of their own (Downloads → Get lyrics…) with their own `dl.py` process, so songs can download
  while lyrics are fetched.
- Make your own theme (Settings → Theme → Create your own…): pick the colours, see a preview, and Sleeve refuses
  combinations that are hard to read. It can be edited or removed later.
- Every playlist cover has a play button, and an open playlist has Play, Shuffle and Add to queue.
- A proper box for naming a new playlist, and a new design for the New playlist tile.

### Changed

- `install.sh` run from the web installs the newest published release (with the source as a fallback), so a normal
  install is never ahead of `sleeve --update`.
- The album art is bigger by default (up to 1400 px in Settings) and sits on the same line as the transport buttons.
- `sleeve --update` on a copy newer than the newest release says it is a development copy and to pull the source and
  run `./install.sh` again.
- Settings drop-downs no longer change when the page is scrolled over them.

### Fixed

- A theme you pick by hand (Dusk, or your own) kept turning into the cover's colour as soon as a song played with "Match
  the colours of the song" on. It now keeps its own accent; seasons and holidays still follow the cover.
- The play buttons in the player bar were off the middle of the window (about 100 px at 2560 wide) because the song on
  the left and the volume on the right were different widths; both sides now have equal limits, so the buttons are at
  the window's center at every size. A test checks it from 800 to 2560 wide.

- Grids of covers (Playlists, Library albums) lost a whole column at some window widths: Qt keeps the scrollbar's room
  reserved inside a viewport that is already narrower, and the tile size did not allow for it. A sweep test over window
  widths guards it.
- Resizing the window was laggy: every pixel of a drag rebuilt every visible tile and re-rendered (and re-blurred) the
  background. A drag now stretches what is there and does the real work once it pauses; the names on tiles are drawn
  once into the tile instead of at every repaint.
- The scroll speed setting did nothing for touchpads and other devices that report pixels; it now scales those too (the
  default still moves 1:1 with the finger). A test checks it on lists, tables, scroll areas and the cover grid.
- Now Playing: the album art could start above the top of the playlist beside it; it now never starts above the lists,
  and stays centered over the whole page whichever panels are open.
- The scrollbar handle is a pill (it was a barely rounded rectangle).
- The updater says "newer than the newest published release" for a copy that is ahead of GitHub's releases, instead of
  "you have the newest version".
- The test suite no longer publishes a fake media player on the desktop's own session bus (it uses a private one).

- Memory: the album and playlist grids kept a full-size cover for every tile ever drawn (a library of 3,600 albums
  reached gigabytes); they now keep a few hundred and draw the rest again when needed.
- A click no longer leaves a dashed ring on the Identity tabs or a frame around the sliders; Tab still shows one.
- Playlist covers: a new picture replaces the old one at once, a changed playlist gets a fresh mosaic, and renaming
  or deleting one playlist can no longer overwrite or remove another's cover.
- A playlist title colour that cannot be read on the dark background is refused (and not painted if one was saved).
- The Playlists page no longer pushes the window wider than it is: the edit buttons and the update buttons wrap.
  With no playlists it says what to do. Playlist files are read again only when they changed.
- A track or disc tag that only looks like a digit (such as "²") no longer stops a library scan.
- Previous goes back to the song you actually heard before, also with shuffle on (it used to play whatever sat above
  the current song in the queue). The history starts over with a new queue.
- Listening history now keeps adding to a play while you keep listening (each play used to stay at 30 seconds, so the
  hours were far too low); it is saved when the song changes, every minute, and on close.
- Discord cover art shows up sooner: the first lookup starts at once, the covers of the next songs are looked up ahead,
  and a lookup MusicBrainz was too busy for is retried.
- The volume tooltip is just the number, centred above the handle and following it.
- Autumn (harvest gold on olive-brown) and Halloween (pumpkin on purple-black) no longer look alike; the season and
  holiday pickers can be set while the look is switched off or on the other mode.
- The Discord cover is on by default; turning Discord on asks before any online lookup.
- Tests no longer crash Python at exit (exit code 139 failed the Python jobs on GitHub).
- Lyrics now take a new accent colour at once when the song changes, instead of waiting for the next click.
- The window and sidebar size now survive the first layout pass (the remembered size was dropped when the pages and
  player bar were still being built, so a restart could open the window at its layout minimum).
- Security fix: Spotify links are classified by parsed hostname, not by whether the text contains "spotify", so a
  pasted link such as `https://evil.com/?u=open.spotify.com` is no longer mistaken for Spotify.
- Lower idle CPU and GPU use while playing; keyboard focus rings, accessible names and pointer cursors on every button.

### Changed

- Build numbers are written as SemVer build metadata (`v0.2.0+build.99`), not as a pre-release (`-build.99`, which
  would rank below 0.2.0). Version numbers follow Semantic Versioning; the rules are in docs/RELEASING.md.
- Lists and tables lose their stripes and the hard focus ring, and get a soft glass edge.
- The user guide moved out of the app to `docs/guide/` on GitHub, so the app is smaller and the guide can be
  read before installing. The Docs page is gone from the sidebar.

### Added

- The window has fixed size limits: never smaller than 800 x 600 (the smallest size every page is checked at) and never
  bigger than the monitor it is on; the limit is applied again when it is dragged to another monitor. A saved size
  outside the limits is ignored.

- Now Playing has the playlist on the left, the art in the middle and the lyrics on the right, each with a Hide button;
  the round ☰ and ♪ buttons under the art bring them back (remembered). A narrow window shows one panel at a time.
- Sound quality on the Identity page reads at a glance: a verdict ("Mostly OK"), four clearly different colours, and what
  each tier means with its share and count.
- Settings reads as a form: one label column, each hint under its own row.

- Last.fm scrobbling (Settings > Last.fm, off until you connect): your own API key and secret, a two-step browser sign-in, scrobbles by Last.fm's rule (half the song or four minutes), "now playing", and an offline queue that is sent later. The key, secret and session live in `~/.config/sleeve/lastfm.json` (mode 0600); Disconnect forgets them.

- Playlist tiles are frosted glass: the cover blurs and darkens under a band with the name and song count, and an
  **Edit** pill appears when you point at a tile (and **Cover & colour…** in the playlist) for the cover picture and
  title colour. Inside a playlist, and in the Library, songs are a clean list with a cover, title and artist.
- Now Playing names what is playing (the playlist, album, folder or search) instead of "Playlist". Playing All songs
  or Stashed Songs starts in a fresh random order each time.
- The Listening panel says more: plays, songs, artists and time as tiles, minutes per day (per week for a month), your
  top artists, your busiest weekday and usual hour, the change on the week or month before, and how many songs were new.
- **Scroll speed** in Settings > Look (the default is faster than before).
- Playlists made in Sleeve are marked with ◈ in the list (the first look used a star).
- Updating and removing Sleeve from the program itself. Settings > Updates has **Check for updates**, **Update now**
  and **Uninstall Sleeve**, and the command line has `sleeve --update` and `sleeve --uninstall`. A check happens only
  when you press the button, asks first, and sends GitHub nothing but the Sleeve version. Updating installs the wheel
  of the newest GitHub release into Sleeve's own environment; removing deletes that environment, the `sleeve` command,
  the launcher entry and the icon, and keeps your music, playlists and settings. A copy installed by a package manager
  is never touched: Sleeve says which `dnf`, `zypper` or `apt` command to use instead.
- Updates follow the build number as well as the version: a release tagged `v0.2.0+build.99` is an update to a
  copy that is `0.2.0 · build 98`. The release workflow stamps the build number into the package, so an updated
  copy shows its new build. A newer build of the same version is reinstalled without touching Qt and the rest.
- The setup banner on Downloads says **Add IDs** once the music folder is set and only the playlists are missing.
- Discord status can show the album cover (own switch, asks first): the address comes from MusicBrainz and the Cover
  Art Archive, nothing is uploaded, and each album is looked up once.
- Downloads page: **Get dl.py for me** fetches playlist-sync from GitHub with `git` after asking, and switches the page on.
- Optional Discord Rich Presence ("Listening to"), through Discord or arRPC over the local IPC socket. Off by default.
- Settings search; the Identity page has two tabs, Identity and Listening.
- Health page: **Find tags online** fills missing title, artist, album and genre from MusicBrainz. It asks first, sends
  one request a second, only fills empty tags, and shows you the results to tick before anything is written.
- Seasons and holidays looks: seven dark palettes (spring, summer, autumn, winter, Halloween, Christmas and New Year)
  that follow the calendar or can be pinned by hand in Settings > Look, with a switch to turn the whole thing off.
  A holiday wins over a season when both apply. All stay dark so the cover keeps carrying the colour.
- A percentage tooltip on the volume slider while it is dragged or moved with the keys. The Lyrics button and the
  "Vol" label left the player bar; lyrics live on Now Playing, where the words are big enough to read.
- Identity page: a Listening panel with your top songs this week or this month, chosen with a pill switch. It is built
  from what you actually play (a song counts after 30 seconds), kept in a file on this computer, and can be switched
  off or cleared in Settings.
- Restarting while music plays opens the new build as a separate preview instead of replacing the playing copy.
- One-command install: `./install.sh` builds Sleeve from source into a private environment, with a menu entry and icon,
  and `./install.sh --uninstall`.
- Quick search (Ctrl+K) across songs, playlists and folders. An Albums view of covers in the Library.
- Downloads first-run setup (**Set up…**) for the music folder and Spotify playlist links. Sleeve starts without dl.py.
- Health page buttons: play, show in the file manager and run the matching dl.py job.
- Volume ceiling up to 150% through PipeWire, with a hearing warning. Album art size setting. Sound output chooser that
  follows PipeWire when outputs appear and disappear.
- `sleeve --play-pause`, `--next`, `--previous` and `--toggle`, and launcher actions. Works with KDE Connect,
  PlasMusic Toolbar and Maid BT. Build number in the version (`sleeve --version`, Settings).
- Library: genre folders, instant search, a sortable song table with a cached tag scan, and a tag editor for title,
  artist, album and genre.
- Health page: missing title or artist, no genre, low bitrate, same artist and title, and files `dl.py` parked as
  duplicates or broken.
- Identity page: a persona, seven trait meters, charts of genres and artists, sound quality, languages and moods.
- Now Playing: the cover with a gradient background drawn from its colours, a queue with thumbnails, an expandable
  cover, fullscreen album art, and a lyrics tab with synced `.lrc` lyrics (scrolling, click to seek) and plain `.txt`
  lyrics. The small cover in the player bar opens Now Playing.
- Gapless playback with two players and a hand-over before each song ends, queue, shuffle, repeat and seeking.
- Same-volume levelling from ReplayGain tags or `ffmpeg` loudness measurement, and a volume ceiling setting.
- Media keys and desktop media widgets through MPRIS.
- Stash: keep the songs you love (first called liked songs); the diamond button and the Stashed Songs folder.
- Playlists of your own as `.m3u8` files in `Playlists/My Playlists`: create, rename, reorder, remove songs, save the
  queue, add from the Library menu, add the playing song from the player bar, and import by dragging `.m3u8` files
  onto the page. Playlists with music-relative paths or Windows-style separators are understood.
- Playlists made by `dl.py` from Spotify, hidden until you press Show Spotify playlists, and copyable to your own.
- Downloads page: a front end for `dl.py` with fixed actions, a plain-English activity feed, progress, and following of
  downloads started elsewhere. Sleeve asks you to trust `dl.py` (path and SHA-256 fingerprint) before running it.
- Settings: volume ceiling, gapless and same-volume switches, and sixteen accent colours.
- A user guide (since moved to `docs/guide/`).
- Packaging files for a Fedora RPM (not published), a desktop entry and AppStream metadata.
- Continuous integration: ruff, tests on Linux, a package build, bandit, pip-audit and CodeQL. Release
  builds carry build provenance attestations.

### Not included

A Windows build, a Fedora package and publishing to PyPI are planned and are not part of this release.
