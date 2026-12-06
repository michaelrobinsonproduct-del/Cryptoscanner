# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T05:11:16.396373+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47611269394
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 266af256f022bd67df70ea9ba205b591c715a617 (atomic ledger/results publication)
**Ledger generation:** 3202 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 58.5 | 90.822 | 78.283 | +3.45% | -0.49% | 4.41x | 1.7 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1380.71 | 89.847 | 81.468 | +3.98% | -0.73% | 2.20x | 2.8 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DRV/USD | 0.34769 | 82.038 | 69.288 | +5.49% | -0.45% | 7.66x | 13.8 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEAQ/USD | 0.02039 | 81.774 | 68.567 | +8.06% | +0.34% | 2.15x | 14.7 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | LTC/USD | 32.87 | 81.245 | 65.636 | +1.95% | +0.12% | 7.05x | 6.1 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 257.5 | 79.942 | 76.206 | +4.03% | -0.43% | 1.59x | 14.0 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TAO/USD | 146.5705 | 77.164 | 64.212 | +1.70% | -0.41% | 4.17x | 5.3 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.077e-06 | 75.518 | 62.292 | +2.36% | +0.29% | 2.18x | 9.7 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 60.89 | 75.408 | 79.924 | +3.68% | -0.44% | 0.77x | 1.6 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0451876 | 75.309 | 62.700 | +1.57% | -0.16% | 2.34x | 6.5 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 3.7899 | 72.638 | 60.137 | +1.20% | -0.50% | 4.52x | 6.6 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 43796.2 | 69.514 | 65.275 | +1.79% | -0.73% | 1.79x | 4.5 | 2026-12-06T05:11:06.968404+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 81.468 | 1380.71 | -0.73% | 2.20x |
| 2 | HYPE/USD | 79.924 | 60.89 | -0.44% | 0.77x |
| 3 | SOL/USD | 78.283 | 58.5 | -0.49% | 4.41x |
| 4 | XMR/USD | 76.206 | 257.5 | -0.43% | 1.59x |
| 5 | DRV/USD | 69.288 | 0.34769 | -0.45% | 7.66x |
| 6 | PEAQ/USD | 68.567 | 0.02039 | +0.34% | 2.15x |
| 7 | LTC/USD | 65.636 | 32.87 | +0.12% | 7.05x |
| 8 | XBT/USD | 65.275 | 43796.2 | -0.73% | 1.79x |
| 9 | TAO/USD | 64.212 | 146.5705 | -0.41% | 4.17x |
| 10 | XDG/USD | 62.700 | 0.0451876 | -0.16% | 2.34x |
| 11 | PEPE/USD | 62.292 | 3.077e-06 | +0.29% | 2.18x |
| 12 | UNI/USD | 60.137 | 3.7899 | -0.50% | 4.52x |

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

- Persisted scans: 3202; predictions: 29385; observations: 1941960.
- Matured sampled outcomes across 1/6/24/48h: 82224; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 484 (sampled only; not a success-rate estimate).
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

**Writer:** 47611269394 · **Generation:** 3202 · **Legacy run:** 47611269394
**Main quote time:** 2026-12-06T05:11:16.396373+00:00 · **Legacy report time:** 2026-12-06T05:11:51.022312+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 58.5 | 90.82 | -0.49% | 4.41x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1380.71 | 89.85 | -0.73% | 2.20x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | DRV/USD | 0.34769 | 82.04 | -0.45% | 7.66x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 4 | PEAQ/USD ⭐ | 0.02039 | 81.77 | +0.34% | 2.15x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 5 | LTC/USD | 32.87 | 81.24 | +0.12% | 7.05x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 257.5 | 79.94 | -0.43% | 1.59x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 7 | TAO/USD | 146.5705 | 77.16 | -0.41% | 4.17x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD | 3.077e-06 | 75.52 | +0.29% | 2.18x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD | 60.89 | 75.41 | -0.44% | 0.77x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0451876 | 75.31 | -0.16% | 2.34x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 3.7899 | 72.64 | -0.50% | 4.52x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 43796.2 | 69.51 | -0.73% | 1.79x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.00741 | 77.97 | +1.51% | 1.58x | 4744 | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |
| 2 | PEAQ/USD ⭐ | 0.02029 | 76.19 | +0.34% | 2.15x | 5166 | STRONG 98/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEAQ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
