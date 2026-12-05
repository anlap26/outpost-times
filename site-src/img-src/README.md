# Image sources (unwatermarked)

Put original article, hero and Open Graph images here. `python3 site-src/build.py`
(or `python3 site-src/watermark.py`) writes watermarked copies to `docs/assets/img/`.

- Do not edit files in `docs/assets/img/` by hand — they are generated.
- If a daily routine still drops a new image into `docs/assets/img/`, the next
  build copies it here first and then watermarks it, so it is never stamped twice.
- The stamp is the Outpost Times seal at ~13% of image width, ~65% opacity,
  bottom-right, plus the text `outposttimes.com`.
