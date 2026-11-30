# T-Embed companion: planning only

No firmware, purchase or install work until Jacob asks. The device is **read-only**: it never holds a wallet, API, trading or Discord credential and cannot send commands.

## Data

- Polls the public, sanitized `data/system/status.json` (same raw URL as CyberHQ) over Wi-Fi, every 5–10 minutes.
- The repo is public, so no secret is needed. The only credential on the device is the home Wi-Fi password, stored in its own config and never in this repo.

## Colours

| Colour | Meaning | Trigger in status.json |
|---|---|---|
| Green | positive **paper** result or event | a new milestone with a positive paper P&L |
| Red | negative **paper** result or event | a new milestone with a negative P&L, or a failed verdict (e.g. maker-100 FAILED) |
| Purple | research / team message | a new owner decision or backlog change |
| Yellow | warning / data health | any `freshness.*.state == STALE`, `tests.state == FAIL`, agents below total, `live_execution != DISABLED` |

## Rotary menu

1. **System**: mode, live flag, SHA, last update.
2. **Strategy #1**: state, trend definition.
3. **Results**: 5m and maker lines.
4. **Agents**: green / total.
5. **Research**: open owner decisions.
6. **Warnings**: stale feeds, failed tests.

## Open questions for later

- Exact board model and screen size.
- Firmware stack (Arduino / ESP-IDF).
- Whether polling GitHub raw stays within its unauthenticated rate limit. At one request per 5 minutes it does, with large margin.
