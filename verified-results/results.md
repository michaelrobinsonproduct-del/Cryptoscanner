# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T04:11:16.351837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48928673794
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30e5efdfe6618f9649c652f69b1d3bccc0bc910b (atomic ledger/results publication)
**Ledger generation:** 3864 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1051 | 116.750 | 80.917 | +9.14% | +4.17% | 6.15x | 19.0 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | SYRUP/USD | 0.07133 | 74.637 | 70.322 | +6.27% | +1.13% | 0.87x | 9.8 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.814 | 71.831 | 52.150 | +2.36% | +0.94% | 2.69x | 1.7 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1458.47 | 68.265 | 59.638 | +0.67% | +0.22% | 1.75x | 0.1 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.77933 | 65.003 | 59.482 | +0.68% | +0.17% | 1.47x | 0.5 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 731.18 | 61.581 | 67.194 | +1.99% | +0.62% | 0.13x | 3.4 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 47493.1 | 61.127 | 63.348 | +1.19% | +0.19% | 0.68x | 0.0 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.81 | 59.266 | 60.489 | +0.91% | +0.33% | 0.71x | 1.7 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.585 | 57.863 | 62.748 | +1.35% | +0.58% | 0.22x | 3.4 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5912 | 57.110 | 60.137 | +0.98% | +0.90% | 0.25x | 3.5 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.639e-06 | 52.005 | 44.461 | +1.11% | +0.44% | 1.53x | 2.7 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 12 | EVAA/USD | 0.6504 | 51.912 | 77.353 | +7.56% | -4.61% | 0.76x | 1.5 | 2026-12-12T04:11:08.015462+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 80.917 | 0.1051 | +4.17% | 6.15x |
| 2 | EVAA/USD | 77.353 | 0.6504 | -4.61% | 0.76x |
| 3 | SYRUP/USD | 70.322 | 0.07133 | +1.13% | 0.87x |
| 4 | ZEC/USD | 67.194 | 731.18 | +0.62% | 0.13x |
| 5 | XBT/USD | 63.348 | 47493.1 | +0.19% | 0.68x |
| 6 | SUI/USD | 62.748 | 0.585 | +0.58% | 0.22x |
| 7 | SOL/USD | 60.489 | 57.81 | +0.33% | 0.71x |
| 8 | NEAR/USD | 60.137 | 2.5912 | +0.90% | 0.25x |
| 9 | ETH/USD | 59.638 | 1458.47 | +0.22% | 1.75x |
| 10 | XRP/USD | 59.482 | 0.77933 | +0.17% | 1.47x |
| 11 | AVAX/USD | 52.150 | 5.814 | +0.94% | 2.69x |
| 12 | PEPE/USD | 44.461 | 3.639e-06 | +0.44% | 1.53x |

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

- Persisted scans: 3864; predictions: 36605; observations: 2338549.
- Matured sampled outcomes across 1/6/24/48h: 105538; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 771 (sampled only; not a success-rate estimate).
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

**Writer:** 48928673794 · **Generation:** 3864 · **Legacy run:** 48928673794
**Main quote time:** 2026-12-12T04:11:16.351837+00:00 · **Legacy report time:** 2026-12-12T04:12:01.048723+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1051 | 116.75 | +4.17% | 6.15x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | SYRUP/USD | 0.07133 | 74.64 | +1.13% | 0.87x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 3 | AVAX/USD ⭐ | 5.814 | 71.83 | +0.94% | 2.69x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1458.47 | 68.27 | +0.22% | 1.75x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77933 | 65.00 | +0.17% | 1.47x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 731.18 | 61.58 | +0.62% | 0.13x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 47493.1 | 61.13 | +0.19% | 0.68x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.81 | 59.27 | +0.33% | 0.71x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.585 | 57.86 | +0.58% | 0.22x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.5912 | 57.11 | +0.90% | 0.25x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.639e-06 | 52.01 | +0.44% | 1.53x | STRONG 71/100 | HIGH 55/100 | Watch |
| 12 | EVAA/USD | 0.6504 | 51.91 | -4.61% | 0.76x | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1044 | 95.27 | +4.17% | 6.15x | 3648 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | AVAX/USD ⭐ | 5.812 | 74.09 | +0.94% | 2.69x | 2541 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1457.84 | 63.02 | +0.22% | 1.75x | 37786 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.77897 | 61.69 | +0.17% | 1.47x | 25359 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, AVAX/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
