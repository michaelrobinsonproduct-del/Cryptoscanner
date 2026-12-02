# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:23:09.496198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46890265617
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c086b904b740ea4ba973d23fb6dc8fa975071cf6 (atomic ledger/results publication)
**Ledger generation:** 2733 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.027028 | 81.290 | 65.834 | +5.39% | +1.27% | 1.91x | 6.3 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1678.74 | 75.982 | 62.170 | +1.03% | +0.24% | 2.26x | 0.1 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 59851.8 | 73.463 | 57.521 | +0.36% | +0.19% | 2.77x | 0.0 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0591643 | 73.040 | 56.500 | +0.82% | +0.31% | 3.89x | 0.5 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 149.76 | 72.162 | 67.421 | +4.44% | +0.58% | 1.18x | 4.7 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.0778 | 69.076 | 57.431 | +3.72% | +0.61% | 1.86x | 7.7 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6747 | 63.587 | 58.912 | +1.11% | +0.15% | 1.39x | 3.0 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 8.98459 | 56.720 | 57.849 | +0.89% | +0.43% | 0.67x | 2.9 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | RARE/USD | 0.01117 | 52.317 | 63.179 | +7.61% | -0.62% | 0.22x | 26.9 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.29317 | 51.764 | 50.155 | +1.70% | +0.00% | 1.16x | 1.0 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | OP/USD | 0.07339 | 43.245 | 44.601 | +1.90% | +0.60% | 0.56x | 4.1 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XAUT/USD | 3634.9 | 35.369 | 41.791 | +1.27% | +0.22% | 0.25x | 0.6 | 2026-12-02T13:23:02.882300+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 67.421 | 149.76 | +0.58% | 1.18x |
| 2 | SENT/USD | 65.834 | 0.027028 | +1.27% | 1.91x |
| 3 | RARE/USD | 63.179 | 0.01117 | -0.62% | 0.22x |
| 4 | ETH/USD | 62.170 | 1678.74 | +0.24% | 2.26x |
| 5 | SUI/USD | 58.912 | 0.6747 | +0.15% | 1.39x |
| 6 | LINK/USD | 57.849 | 8.98459 | +0.43% | 0.67x |
| 7 | XBT/USD | 57.521 | 59851.8 | +0.19% | 2.77x |
| 8 | CC/USD | 57.431 | 0.0778 | +0.61% | 1.86x |
| 9 | XDG/USD | 56.500 | 0.0591643 | +0.31% | 3.89x |
| 10 | TRX/USD | 50.155 | 0.29317 | +0.00% | 1.16x |
| 11 | OP/USD | 44.601 | 0.07339 | +0.60% | 0.56x |
| 12 | XAUT/USD | 41.791 | 3634.9 | +0.22% | 0.25x |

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

- Persisted scans: 2733; predictions: 24862; observations: 1657199.
- Matured sampled outcomes across 1/6/24/48h: 68103; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 314 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46890265617 · **Generation:** 2733 · **Legacy run:** 46890265617
**Main quote time:** 2026-12-02T13:23:09.496198+00:00 · **Legacy report time:** 2026-12-02T13:24:09.972739+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.027028 | 81.29 | +1.27% | 1.91x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1678.74 | 75.98 | +0.24% | 2.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 59851.8 | 73.46 | +0.19% | 2.77x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0591643 | 73.04 | +0.31% | 3.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 149.76 | 72.16 | +0.58% | 1.18x | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | CC/USD ⭐ | 0.0778 | 69.08 | +0.61% | 1.86x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.6747 | 63.59 | +0.15% | 1.39x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 8.98459 | 56.72 | +0.43% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | RARE/USD | 0.01117 | 52.32 | -0.62% | 0.22x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 10 | TRX/USD | 0.29317 | 51.76 | +0.00% | 1.16x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | OP/USD | 0.07339 | 43.24 | +0.60% | 0.56x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 12 | XAUT/USD | 3634.9 | 35.37 | +0.22% | 0.25x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 149.9 | 82.04 | +0.58% | 1.18x | 6193 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | SENT/USD ⭐ | 0.026993 | 78.19 | +1.27% | 1.91x | 5533 | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.0778 | 75.06 | +0.61% | 1.86x | 5120 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1680.86 | 71.52 | +0.24% | 2.26x | 44566 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0592164 | 69.13 | +0.31% | 3.89x | 6373 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 59910.9 | 65.13 | +0.19% | 2.77x | 139611 | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6745 | 62.57 | +0.15% | 1.39x | 4970 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SENT/USD, ETH/USD, XBT/USD, XDG/USD, QNT/USD, CC/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
