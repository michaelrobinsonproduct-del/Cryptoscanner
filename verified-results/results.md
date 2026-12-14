# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T20:07:46.074406+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49380292561
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da5dcdd30113351bd78d6b0f294fa6f289bd44ac (atomic ledger/results publication)
**Ledger generation:** 4153 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.3 | 80.166 | 63.880 | +1.38% | +0.26% | 3.22x | 1.6 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 40.3 | 73.762 | 58.514 | +0.70% | +0.05% | 2.54x | 2.5 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CRO/USD | 0.03678 | 67.533 | 64.516 | +11.56% | +0.24% | 1.18x | 27.3 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04124 | 66.675 | 74.265 | +7.37% | -0.22% | 0.35x | 24.4 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.09405 | 52.299 | 46.001 | +1.18% | +0.49% | 1.38x | 8.5 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278338 | 42.109 | 43.023 | +0.77% | +0.13% | 0.84x | 0.0 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.03902 | 36.350 | 36.560 | +3.17% | +0.25% | 0.85x | 38.3 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07069 | 34.066 | 35.849 | +0.80% | +0.09% | 0.78x | 9.9 | 2026-12-14T20:07:36.478149+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 74.265 | 0.04124 | -0.22% | 0.35x |
| 2 | CRO/USD | 64.516 | 0.03678 | +0.24% | 1.18x |
| 3 | HYPE/USD | 63.880 | 62.3 | +0.26% | 3.22x |
| 4 | LTC/USD | 58.514 | 40.3 | +0.05% | 2.54x |
| 5 | ALGO/USD | 46.001 | 0.09405 | +0.49% | 1.38x |
| 6 | TRX/USD | 43.023 | 0.278338 | +0.13% | 0.84x |
| 7 | FIGHT/USD | 36.560 | 0.03902 | +0.25% | 0.85x |
| 8 | CC/USD | 35.849 | 0.07069 | +0.09% | 0.78x |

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

- Persisted scans: 4153; predictions: 39988; observations: 2512452.
- Matured sampled outcomes across 1/6/24/48h: 118863; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49380292561 · **Generation:** 4153 · **Legacy run:** 49380292561
**Main quote time:** 2026-12-14T20:07:46.074406+00:00 · **Legacy report time:** 2026-12-14T20:08:16.551327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.3 | 80.17 | +0.26% | 3.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 40.3 | 73.76 | +0.05% | 2.54x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | CRO/USD ⭐ | 0.03678 | 67.53 | +0.24% | 1.18x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | STRK/USD | 0.04124 | 66.68 | -0.22% | 0.35x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 5 | ALGO/USD | 0.09405 | 52.30 | +0.49% | 1.38x | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD | 0.278338 | 42.11 | +0.13% | 0.84x | WEAK 41/100 | HIGH 62/100 | Watch |
| 7 | FIGHT/USD | 0.03902 | 36.35 | +0.25% | 0.85x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | CC/USD | 0.07069 | 34.07 | +0.09% | 0.78x | WEAK 37/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.31 | 74.36 | +0.26% | 3.22x | 13156 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CRO/USD ⭐ | 0.03678 | 73.34 | +0.24% | 1.18x | 3914 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** HYPE/USD, CRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
