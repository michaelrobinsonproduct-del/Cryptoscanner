# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T14:35:09.429847+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51356413295
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2fb0f091bb294ff4c9b67846d7c786dec5058e0e (atomic ledger/results publication)
**Ledger generation:** 5163 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00841 | 59.678 | 66.024 | +5.26% | -1.41% | 1.07x | 23.9 | 2026-12-23T14:35:06.471008+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | RIVER/USD | 1.1878 | 45.694 | 56.907 | +6.53% | -1.23% | 0.50x | 40.6 | 2026-12-23T14:35:06.471008+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 3 | WLFI/USD | 0.00662 | 41.556 | 46.154 | +2.95% | -0.60% | 0.84x | 15.1 | 2026-12-23T14:35:06.471008+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | XTEN/USD | 0.1723 | 38.023 | 35.994 | +3.17% | +0.35% | 1.03x | 34.9 | 2026-12-23T14:35:06.471008+00:00 | Not calibrated | WEAK 44/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 66.024 | 0.00841 | -1.41% | 1.07x |
| 2 | RIVER/USD | 56.907 | 1.1878 | -1.23% | 0.50x |
| 3 | WLFI/USD | 46.154 | 0.00662 | -0.60% | 0.84x |
| 4 | XTEN/USD | 35.994 | 0.1723 | +0.35% | 1.03x |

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

- Persisted scans: 5163; predictions: 49921; observations: 3118215.
- Matured sampled outcomes across 1/6/24/48h: 147010; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1060 (sampled only; not a success-rate estimate).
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

**Writer:** 51356413295 · **Generation:** 5163 · **Legacy run:** 51356413295
**Main quote time:** 2026-12-23T14:35:09.429847+00:00 · **Legacy report time:** 2026-12-23T14:36:05.488208+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00841 | 59.68 | -1.41% | 1.07x | WEAK 30/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | RIVER/USD | 1.1878 | 45.69 | -1.23% | 0.50x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 3 | WLFI/USD | 0.00662 | 41.56 | -0.60% | 0.84x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | XTEN/USD ⭐ | 0.1723 | 38.02 | +0.35% | 1.03x | MODERATE 54/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1716 | 40.27 | +0.35% | 1.03x | 639 | MODERATE 50/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** XTEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
