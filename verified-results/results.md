# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T07:33:12.056347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48736075609
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d889b6d0bbe3e95eb4a37ab4e4a93fe60832d3e2 (atomic ledger/results publication)
**Ledger generation:** 3771 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 25s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10074 | 94.447 | 78.853 | +4.33% | +0.12% | 4.25x | 12.9 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12145 | 75.836 | 76.505 | +3.54% | -1.61% | 1.74x | 3.9 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | XMR/USD | 348.3 | 65.525 | 56.821 | +1.41% | +1.21% | 1.26x | 10.0 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 36.42 | 62.557 | 59.829 | +1.08% | -0.44% | 1.49x | 5.5 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRX/USD | 0.269331 | 57.430 | 42.270 | +0.39% | +0.03% | 3.03x | 1.4 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PAXG/USD | 3659.45 | 52.308 | 39.032 | +0.30% | +0.15% | 2.25x | 1.6 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SENT/USD | 0.023769 | 51.208 | 43.933 | +2.41% | +0.10% | 1.68x | 7.6 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 8 | CAP/USD | 0.102718 | 42.040 | 48.973 | +2.40% | -0.55% | 0.58x | 13.6 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | AUD/USD | 0.65086 | 41.186 | 37.986 | +0.28% | +0.06% | 1.29x | 2.6 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | MODERATE 46/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4796 | 35.952 | 33.531 | +0.93% | +0.67% | 0.91x | 12.2 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0470522 | 35.023 | 44.243 | +0.33% | +0.05% | 0.05x | 0.2 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ENA/USD | 0.0936 | 24.317 | 35.500 | +0.75% | -0.32% | 0.04x | 21.4 | 2026-12-11T07:32:46.981722+00:00 | Not calibrated | WEAK 7/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 78.853 | 0.10074 | +0.12% | 4.25x |
| 2 | XLM/USD | 76.505 | 0.12145 | -1.61% | 1.74x |
| 3 | LTC/USD | 59.829 | 36.42 | -0.44% | 1.49x |
| 4 | XMR/USD | 56.821 | 348.3 | +1.21% | 1.26x |
| 5 | CAP/USD | 48.973 | 0.102718 | -0.55% | 0.58x |
| 6 | XDG/USD | 44.243 | 0.0470522 | +0.05% | 0.05x |
| 7 | SENT/USD | 43.933 | 0.023769 | +0.10% | 1.68x |
| 8 | TRX/USD | 42.270 | 0.269331 | +0.03% | 3.03x |
| 9 | PAXG/USD | 39.032 | 3659.45 | +0.15% | 2.25x |
| 10 | AUD/USD | 37.986 | 0.65086 | +0.06% | 1.29x |
| 11 | ENA/USD | 35.500 | 0.0936 | -0.32% | 0.04x |
| 12 | PEARL/USD | 33.531 | 1.4796 | +0.67% | 0.91x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3771; predictions: 35503; observations: 2282851.
- Matured sampled outcomes across 1/6/24/48h: 101110; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48736075609 · **Generation:** 3771 · **Legacy run:** 48736075609
**Main quote time:** 2026-12-11T07:33:12.056347+00:00 · **Legacy report time:** 2026-12-11T07:34:04.169096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10074 | 94.45 | +0.12% | 4.25x | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.12145 | 75.84 | -1.61% | 1.74x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 3 | XMR/USD ⭐ | 348.3 | 65.52 | +1.21% | 1.26x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 36.42 | 62.56 | -0.44% | 1.49x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | TRX/USD | 0.269331 | 57.43 | +0.03% | 3.03x | STRONG 74/100 | HIGH 55/100 | Watch |
| 6 | PAXG/USD ⭐ | 3659.45 | 52.31 | +0.15% | 2.25x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | SENT/USD ⭐ | 0.023769 | 51.21 | +0.10% | 1.68x | STRONG 71/100 | HIGH 67/100 | Watch |
| 8 | CAP/USD | 0.102718 | 42.04 | -0.55% | 0.58x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | AUD/USD ⭐ | 0.65086 | 41.19 | +0.06% | 1.29x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 10 | PEARL/USD | 1.4796 | 35.95 | +0.67% | 0.91x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 11 | XDG/USD | 0.0470522 | 35.02 | +0.05% | 0.05x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | ENA/USD | 0.0936 | 24.32 | -0.32% | 0.04x | WEAK 7/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1008 | 93.36 | +0.12% | 4.25x | 15650 | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD | 0.7195 | 70.57 | +1.09% | 1.81x | 1854 | MODERATE 65/100 | EXTREME 89/100 | Do nothing |
| 3 | XMR/USD ⭐ | 348.98 | 59.18 | +1.21% | 1.26x | 8682 | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | SENT/USD ⭐ | 0.023784 | 55.20 | +0.10% | 1.68x | 3557 | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | PAXG/USD ⭐ | 3661.21 | 47.21 | +0.15% | 2.25x | 2169 | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | AUD/USD ⭐ | 0.65123 | 43.45 | +0.06% | 1.29x | 3251 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, XMR/USD, PAXG/USD, SENT/USD, AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
