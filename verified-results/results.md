# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T08:03:50.797383+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51281522596
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 178e63e8e8d4292e63bba9a5961b51be58925774 (atomic ledger/results publication)
**Ledger generation:** 5128 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.18 | 69.367 | 65.082 | +2.09% | +0.82% | 1.02x | 8.3 | 2026-12-23T08:03:47.272382+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 2 | JTO/USD | 0.15066 | 55.115 | 39.481 | +2.25% | +0.13% | 13.12x | 15.3 | 2026-12-23T08:03:47.272382+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15757 | 39.243 | 41.396 | +0.48% | +0.02% | 0.78x | 13.4 | 2026-12-23T08:03:47.272382+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TRX/USD | 0.283942 | 35.543 | 43.651 | +0.35% | -0.08% | 0.23x | 2.1 | 2026-12-23T08:03:47.272382+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | WLFI/USD | 0.00645 | 12.127 | 18.482 | +0.31% | -0.15% | 0.44x | 31.1 | 2026-12-23T08:03:47.272382+00:00 | Not calibrated | WEAK 1/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.082 | 30.18 | +0.82% | 1.02x |
| 2 | TRX/USD | 43.651 | 0.283942 | -0.08% | 0.23x |
| 3 | ONDO/USD | 41.396 | 0.15757 | +0.02% | 0.78x |
| 4 | JTO/USD | 39.481 | 0.15066 | +0.13% | 13.12x |
| 5 | WLFI/USD | 18.482 | 0.00645 | -0.15% | 0.44x |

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

- Persisted scans: 5128; predictions: 49760; observations: 3097180.
- Matured sampled outcomes across 1/6/24/48h: 146135; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51281522596 · **Generation:** 5128 · **Legacy run:** 51281522596
**Main quote time:** 2026-12-23T08:03:50.797383+00:00 · **Legacy report time:** 2026-12-23T08:04:25.978252+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.18 | 69.37 | +0.82% | 1.02x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | JTO/USD ⭐ | 0.15066 | 55.11 | +0.13% | 13.12x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | ONDO/USD | 0.15757 | 39.24 | +0.02% | 0.78x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | TRX/USD | 0.283942 | 35.54 | -0.08% | 0.23x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | WLFI/USD | 0.00645 | 12.13 | -0.15% | 0.44x | WEAK 1/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.128 | 63.95 | +0.82% | 1.02x | 9047 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | JTO/USD ⭐ | 0.15055 | 53.12 | +0.13% | 13.12x | 2135 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, JTO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
