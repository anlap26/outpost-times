# New Zealand and Paraguay Telegram setup (done 6 Dec 2026)

Chats are standalone forums and must stay unlinked from the channels.
Telegram deletes forum topics if a group is attached as a channel discussion group.

## New Zealand

- Channel https://t.me/outposttimes_nz (`@outposttimes_nz`), id `-1005967854263`
- Chat invite https://t.me/+Ho9WNiEG4WMzODNk, id `-1005602737754` — public username `chat_outposttimes_nz` later, when Telegram allows it
- Topics: news 5, residence 7, housing 9, work 11, market 13, chat 15

## Paraguay

Kelli's invite links, checked against the public t.me page titles (the first link she sent is the chat, the second is the channel):

- Channel https://t.me/+pHolhD7U3MplZDc0, id `-1006058791275` — still private; public username `outposttimes_paraguay` later
- Chat https://t.me/+jp9NdQOldjJjNTRk, id `-1005875098033` — public username `chat_outposttimes_paraguay` later
- Topics: news 6, residence 8, housing 10, work 12, market 14, chat 16

## Setup script

`python3 site-src/nz_py_forum_setup.py --dry-run`

Already run with `--photos --descriptions --invites --topics --pin-channels`. Do not re-run `--topics`: it would create duplicate topics.

## Autopost

`site-src/telegram_post.py` sends new `/ru/new-zealand/` and `/ru/paraguay/` articles to the matching channel with the «Обсудить в чате» button.

## When public usernames exist, update these places

1. `site-src/site.json` → `telegram_chats.new-zealand.url` and `chat_username` (`https://t.me/chat_outposttimes_nz`, `@chat_outposttimes_nz`)
2. `site-src/site.json` → `telegram_chats.paraguay.channel_url` and `channel_username` (`https://t.me/outposttimes_paraguay`, `@outposttimes_paraguay`)
3. `site-src/site.json` → `telegram_chats.paraguay.url` and `chat_username` (`https://t.me/chat_outposttimes_paraguay`, `@chat_outposttimes_paraguay`)
4. Channel and chat descriptions that still use invite links (Paraguay)
5. The pinned intro posts in both channels, if they still point at invite links
6. Rebuild the site so the country-page banner and the article-end «Подписаться» block pick up the public URLs
