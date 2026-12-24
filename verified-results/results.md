# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T02:44:29.560241+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51493407225
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9681d5e44741e81567533f89e4d9f8674cf20c4 (atomic ledger/results publication)
**Ledger generation:** 5225 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1530.18 | 69.902 | 56.931 | +0.37% | -0.01% | 2.30x | 1.3 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 170.4297 | 60.832 | 59.440 | +0.99% | +0.20% | 1.04x | 4.9 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 47123.5 | 60.575 | 56.760 | +0.25% | +0.02% | 1.37x | 0.0 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.875 | 56.990 | 40.710 | +0.55% | +0.26% | 3.73x | 5.1 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 4.3738 | 40.606 | 36.795 | +0.36% | -0.70% | 1.73x | 2.5 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16285 | 38.050 | 39.992 | +0.78% | -0.20% | 0.91x | 8.0 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4433 | 37.841 | 38.766 | +0.78% | +0.07% | 0.87x | 5.5 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 8 | LINK/USD | 7.76494 | 33.892 | 41.464 | +0.70% | -0.11% | 0.30x | 3.3 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03656 | 29.761 | 39.879 | +0.33% | -0.30% | 0.14x | 5.5 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.11651 | 29.098 | 27.217 | +0.36% | +0.30% | 1.04x | 21.5 | 2026-12-24T02:44:23.522391+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 59.440 | 170.4297 | +0.20% | 1.04x |
| 2 | ETH/USD | 56.931 | 1530.18 | -0.01% | 2.30x |
| 3 | XBT/USD | 56.760 | 47123.5 | +0.02% | 1.37x |
| 4 | LINK/USD | 41.464 | 7.76494 | -0.11% | 0.30x |
| 5 | AVAX/USD | 40.710 | 5.875 | +0.26% | 3.73x |
| 6 | ONDO/USD | 39.992 | 0.16285 | -0.20% | 0.91x |
| 7 | NIGHT/USD | 39.879 | 0.03656 | -0.30% | 0.14x |
| 8 | PEARL/USD | 38.766 | 1.4433 | +0.07% | 0.87x |
| 9 | UNI/USD | 36.795 | 4.3738 | -0.70% | 1.73x |
| 10 | USELESS/USD | 27.217 | 0.11651 | +0.30% | 1.04x |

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

- Persisted scans: 5225; predictions: 50459; observations: 3155496.
- Matured sampled outcomes across 1/6/24/48h: 148952; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51493407225 · **Generation:** 5225 · **Legacy run:** 51493407225
**Main quote time:** 2026-12-24T02:44:29.560241+00:00 · **Legacy report time:** 2026-12-24T02:45:11.608348+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1530.18 | 69.90 | -0.01% | 2.30x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD ⭐ | 170.4297 | 60.83 | +0.20% | 1.04x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 47123.5 | 60.58 | +0.02% | 1.37x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD | 5.875 | 56.99 | +0.26% | 3.73x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.3738 | 40.61 | -0.70% | 1.73x | WEAK 40/100 | HIGH 66/100 | Watch |
| 6 | ONDO/USD | 0.16285 | 38.05 | -0.20% | 0.91x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 7 | PEARL/USD | 1.4433 | 37.84 | +0.07% | 0.87x | WEAK 39/100 | HIGH 67/100 | Watch |
| 8 | LINK/USD | 7.76494 | 33.89 | -0.11% | 0.30x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NIGHT/USD | 0.03656 | 29.76 | -0.30% | 0.14x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | USELESS/USD | 0.11651 | 29.10 | +0.30% | 1.04x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.77532 | 61.94 | +0.19% | 4.37x | 20463 | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 170.4929 | 56.73 | +0.32% | 1.40x | 9538 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD | 0.284828 | 53.17 | +0.11% | 3.59x | 4896 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
