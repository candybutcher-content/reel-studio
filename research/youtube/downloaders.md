# YouTube downloader repos

GitHub search on 2026-11-11 (`gh search repos`, last push checked with `gh api`). Nothing was installed or run except yt-dlp.

De facto standard: **yt-dlp/yt-dlp** (206.7k stars, pushed 2026-11-04). Almost every GUI and self-hosted tool wraps it. It is a dependency of this project: `uv run yt-dlp <url>`.

## CLI and libraries
| Repo | Stars | Last push | Lang | Notes |
|---|---|---|---|---|
| yt-dlp/yt-dlp | 206.7k | 2026-11-04 | Python | Standard. 1000+ sites. |
| ytdl-org/youtube-dl | 141.5k | 2026-11-06 | Python | Original; releases lag, prefer yt-dlp. |
| fent/node-ytdl-core | 4.7k | 2026-11-10 | JS | Native, breaks often. |
| kkdai/youtube | 3.9k | 2026-11-08 | Go | Native, not a yt-dlp wrapper. |
| JuanBindez/pytubefix | 1.7k | 2026-10-16 | Python | Maintained pytube fork. |
| pytube/pytube | 13.2k | 2024-08-15 | Python | Dead. |
| xdagiz/xytz | 657 | 2026-10-16 | Go | TUI. |
| Athlon1600/youtube-downloader | 937 | 2026-06-02 | PHP | No yt-dlp. |
| sealedtx/java-youtube-downloader | 482 | 2025-05-27 | Java | Stale. |
| rylio/ytdl | 831 | 2020-08-11 | Go | Archived. |

## GUI apps
| Repo | Stars | Last push | Lang | Notes |
|---|---|---|---|---|
| JunkFood02/Seal | 30.5k | 2026-09-25 | Kotlin | Android, yt-dlp. |
| Tyrrrz/YoutubeDownloader | 16.7k | 2026-11-06 | C# | Win/mac/Linux, own YoutubeExplode lib. |
| deniscerri/ytdlnis | 11.1k | 2026-11-10 | Kotlin | Android, yt-dlp. |
| aandrew-me/ytDownloader | 10.6k | 2026-11-09 | JS | Electron, cross-platform, yt-dlp. |
| jely2002/youtube-dl-gui | 9.7k | 2026-10-31 | Rust | Open Video Downloader (Tauri), yt-dlp. |
| NickvisionApps/Parabolic | 7.6k | 2026-11-09 | C# | Linux/Windows, yt-dlp. |
| mhogomchungu/media-downloader | 5.1k | 2026-11-10 | C++ | Qt, yt-dlp + gallery-dl. |
| oop7/YTSage | 4.7k | 2026-11-09 | Python | PySide6, yt-dlp. |
| ErrorFlynn/ytdlp-interface | 3.4k | 2026-05-19 | C++ | Windows only. |
| axcore/tartube | 3.2k | 2026-10-27 | Python | GTK, channel manager. |
| kannagi0303/yt-dlp-gui | 2.7k | 2026-11-02 | C# | Windows only. |
| vanloctech/youwee | 1.6k | 2026-10-30 | TS | Cross-platform. |
| MrS0m30n3/youtube-dl-gui | 9.4k | 2022-12-06 | Python | Dead. |
| dsymbol/yt-dlp-gui | 1.5k | 2026-03-02 | Python | Archived. |

## Self-hosted
| Repo | Stars | Last push | Lang | Notes |
|---|---|---|---|---|
| alexta69/metube | 15.2k | 2026-11-10 | Python | Docker web UI for yt-dlp. Most popular. |
| tubearchivist/tubearchivist | 8.6k | 2026-10-25 | Python | Channel archive media server. |
| kieraneglin/pinchflat | 5.5k | 2025-12-16 | Elixir | Auto-download channels/playlists. |
| Tzahi12345/YoutubeDL-Material | 3.2k | 2026-03-08 | TS | Web UI. |
| ArchiveBox/ArchiveBox | 29k | 2026-11-10 | Python | General web archiver, uses yt-dlp. |
