# Brazil Telegram setup (done 6 Dec 2026)

- Channel https://t.me/outposttimes_brazil, id -1005873864164
- Chat https://t.me/chat_outposttimes_brazil, id -1005651318228 — an unlinked forum (do NOT link it to the channel: Telegram deletes topics in a linked group)
- Topics: news 6, residence 8, housing 10, work 12, market 14, chat 16 (ids in site.json telegram_chats.brazil.topics)
- Setup script: `python3 site-src/brazil_forum_setup.py --dry-run` (check access). Already run with `--photos --descriptions --topics --update-site-json`; don't re-run `--topics`, it would create duplicates.
- Autopost: site-src/telegram_post.py sends new /ru/brazil/ articles to the channel with the «Обсудить в чате» button.
