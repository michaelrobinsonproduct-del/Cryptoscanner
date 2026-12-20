# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T02:17:55.232794+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50568302238
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ef17d77a9797bd2ce58ed2cadc399b7403b5ec1 (atomic ledger/results publication)
**Ledger generation:** 4739 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.68 | 61.503 | 55.499 | +0.29% | -0.04% | 1.62x | 3.0 | 2026-12-20T02:17:50.631511+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 29.696 | 57.684 | 69.106 | +3.92% | -0.45% | 0.08x | 9.8 | 2026-12-20T02:17:50.631511+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | RIVER/USD | 1.248 | 50.651 | 50.305 | +4.21% | +0.15% | 0.96x | 24.9 | 2026-12-20T02:17:50.631511+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.11431 | 30.762 | 34.331 | +0.84% | +0.25% | 0.52x | 13.2 | 2026-12-20T02:17:50.631511+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1558 | 10.776 | 27.696 | +1.30% | -3.63% | 1.12x | 25.7 | 2026-12-20T02:17:50.631511+00:00 | Not calibrated | WEAK 5/100 | EXTREME 96/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 69.106 | 29.696 | -0.45% | 0.08x |
| 2 | HYPE/USD | 55.499 | 66.68 | -0.04% | 1.62x |
| 3 | RIVER/USD | 50.305 | 1.248 | +0.15% | 0.96x |
| 4 | USELESS/USD | 34.331 | 0.11431 | +0.25% | 0.52x |
| 5 | PONS/USD | 27.696 | 0.1558 | -3.63% | 1.12x |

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

- Persisted scans: 4739; predictions: 46684; observations: 2863589.
- Matured sampled outcomes across 1/6/24/48h: 137666; gap abstentions: 45206. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50568302238 · **Generation:** 4739 · **Legacy run:** 50568302238
**Main quote time:** 2026-12-20T02:17:55.232794+00:00 · **Legacy report time:** 2026-12-20T02:18:37.684493+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.68 | 61.50 | -0.04% | 1.62x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 29.696 | 57.68 | -0.45% | 0.08x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | RIVER/USD | 1.248 | 50.65 | +0.15% | 0.96x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 4 | USELESS/USD | 0.11431 | 30.76 | +0.25% | 0.52x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 5 | PONS/USD | 0.1558 | 10.78 | -3.63% | 1.12x | WEAK 5/100 | EXTREME 96/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02458 | 60.39 | +2.04% | 2.37x | 1941 | STRONG 70/100 | VERY_HIGH 82/100 | Watch |
| 2 | PIEVERSE/USD | 3.6022 | 34.75 | +0.19% | 5.62x | 2931 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
