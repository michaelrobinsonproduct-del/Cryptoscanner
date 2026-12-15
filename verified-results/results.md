# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:38:12.726420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49577686820
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 509a26c6be27e006d20dee55430f65162a270aeb (atomic ledger/results publication)
**Ledger generation:** 4262 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10133 | 111.740 | 94.066 | +11.35% | +0.56% | 2.48x | 11.9 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04541 | 94.880 | 70.755 | +7.28% | +1.83% | 2.82x | 39.6 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00762 | 87.368 | 67.763 | +4.81% | +0.92% | 2.50x | 13.1 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | QNT/USD | 114.66 | 80.139 | 65.312 | +3.12% | -0.03% | 2.83x | 7.9 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.4 | 77.570 | 59.701 | +0.79% | +0.57% | 2.56x | 1.6 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SAPIEN/USD | 0.04158 | 71.329 | 70.574 | +8.22% | +0.85% | 0.65x | 12.0 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ADA/USD | 0.119782 | 70.794 | 55.761 | +1.77% | +0.01% | 2.98x | 8.4 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5626 | 70.722 | 58.824 | +7.45% | +1.27% | 1.56x | 44.9 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | INJ/USD | 4.76 | 67.562 | 59.242 | +2.96% | +0.61% | 1.52x | 6.3 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AAVE/USD | 86.78 | 62.378 | 48.243 | +0.25% | -0.17% | 53.03x | 5.8 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1418 | 61.126 | 57.225 | +5.74% | +1.00% | 0.89x | 28.2 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03452 | 58.903 | 50.721 | +0.32% | -0.49% | 2.06x | 2.9 | 2026-12-15T15:38:05.913334+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.066 | 0.10133 | +0.56% | 2.48x |
| 2 | STRK/USD | 70.755 | 0.04541 | +1.83% | 2.82x |
| 3 | SAPIEN/USD | 70.574 | 0.04158 | +0.85% | 0.65x |
| 4 | MON/USD | 67.763 | 0.00762 | +0.92% | 2.50x |
| 5 | QNT/USD | 65.312 | 114.66 | -0.03% | 2.83x |
| 6 | HYPE/USD | 59.701 | 61.4 | +0.57% | 2.56x |
| 7 | INJ/USD | 59.242 | 4.76 | +0.61% | 1.52x |
| 8 | PEARL/USD | 58.824 | 1.5626 | +1.27% | 1.56x |
| 9 | PONS/USD | 57.225 | 0.1418 | +1.00% | 0.89x |
| 10 | ADA/USD | 55.761 | 0.119782 | +0.01% | 2.98x |
| 11 | NIGHT/USD | 50.721 | 0.03452 | -0.49% | 2.06x |
| 12 | AAVE/USD | 48.243 | 86.78 | -0.17% | 53.03x |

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

- Persisted scans: 4262; predictions: 41056; observations: 2577649.
- Matured sampled outcomes across 1/6/24/48h: 121829; gap abstentions: 37763. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49577686820 · **Generation:** 4262 · **Legacy run:** 49577686820
**Main quote time:** 2026-12-15T15:38:12.726420+00:00 · **Legacy report time:** 2026-12-15T15:38:40.431819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10133 | 111.74 | +0.56% | 2.48x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04541 | 94.88 | +1.83% | 2.82x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00762 | 87.37 | +0.92% | 2.50x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | QNT/USD | 114.66 | 80.14 | -0.03% | 2.83x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 61.4 | 77.57 | +0.57% | 2.56x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | SAPIEN/USD | 0.04158 | 71.33 | +0.85% | 0.65x | MODERATE 61/100 | EXTREME 88/100 | Do nothing |
| 7 | ADA/USD | 0.119782 | 70.79 | +0.01% | 2.98x | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | PEARL/USD ⭐ | 1.5626 | 70.72 | +1.27% | 1.56x | STRONG 75/100 | VERY_HIGH 82/100 | Watch |
| 9 | INJ/USD ⭐ | 4.76 | 67.56 | +0.61% | 1.52x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 10 | AAVE/USD | 86.78 | 62.38 | -0.17% | 53.03x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | PONS/USD | 0.1418 | 61.13 | +1.00% | 0.89x | MODERATE 51/100 | EXTREME 86/100 | Do nothing |
| 12 | NIGHT/USD | 0.03452 | 58.90 | -0.49% | 2.06x | MODERATE 59/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5635 | 93.51 | +1.27% | 1.56x | 7513 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10121 | 92.63 | +0.56% | 2.48x | 11974 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.04541 | 92.11 | +1.83% | 2.82x | 9530 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00762 | 85.14 | +0.92% | 2.50x | 7375 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | USELESS/USD | 0.08557 | 83.86 | +0.93% | 9.91x | 3231 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 6 | INJ/USD ⭐ | 4.764 | 71.91 | +0.61% | 1.52x | 5797 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, STRK/USD, MON/USD, PEARL/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
