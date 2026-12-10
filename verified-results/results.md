# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T21:55:03.798124+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48655671390
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5158dc027343df3b0f79e374bc7d34fc604899a7 (atomic ledger/results publication)
**Ledger generation:** 3724 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10139 | 100.969 | 95.303 | +7.78% | +0.27% | 1.43x | 8.9 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.09989 | 100.582 | 83.755 | +7.25% | +0.37% | 4.19x | 3.2 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | GRASS/USD | 0.3076 | 70.678 | 71.250 | +8.62% | -0.52% | 1.20x | 19.5 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | APE/USD | 0.0517 | 66.165 | 70.991 | +6.29% | +0.76% | 0.14x | 11.6 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | LTC/USD | 36.19 | 53.460 | 57.892 | +0.81% | +0.06% | 0.53x | 5.5 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FET/USD | 0.0889 | 47.969 | 46.368 | +2.30% | +0.00% | 1.16x | 22.4 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4567 | 31.988 | 32.452 | +1.26% | +0.34% | 0.78x | 17.8 | 2026-12-10T21:54:57.594930+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.303 | 0.10139 | +0.27% | 1.43x |
| 2 | CAP/USD | 83.755 | 0.09989 | +0.37% | 4.19x |
| 3 | GRASS/USD | 71.250 | 0.3076 | -0.52% | 1.20x |
| 4 | APE/USD | 70.991 | 0.0517 | +0.76% | 0.14x |
| 5 | LTC/USD | 57.892 | 36.19 | +0.06% | 0.53x |
| 6 | FET/USD | 46.368 | 0.0889 | +0.00% | 1.16x |
| 7 | PEARL/USD | 32.452 | 1.4567 | +0.34% | 0.78x |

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

- Persisted scans: 3724; predictions: 35028; observations: 2254893.
- Matured sampled outcomes across 1/6/24/48h: 99211; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48655671390 · **Generation:** 3724 · **Legacy run:** 48655671390
**Main quote time:** 2026-12-10T21:55:03.798124+00:00 · **Legacy report time:** 2026-12-10T21:55:54.863092+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10139 | 100.97 | +0.27% | 1.43x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD | 0.09989 | 100.58 | +0.37% | 4.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | GRASS/USD | 0.3076 | 70.68 | -0.52% | 1.20x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 4 | APE/USD | 0.0517 | 66.17 | +0.76% | 0.14x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 5 | LTC/USD | 36.19 | 53.46 | +0.06% | 0.53x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | FET/USD | 0.0889 | 47.97 | +0.00% | 1.16x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 7 | PEARL/USD | 1.4567 | 31.99 | +0.34% | 0.78x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
