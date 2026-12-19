# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T08:17:22.123191+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50463616374
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f27afc6fd6cc547ff936fac3f17807852ca1a911 (atomic ledger/results publication)
**Ledger generation:** 4663 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.264e-06 | 111.803 | 95.742 | +7.70% | +0.21% | 4.60x | 4.7 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03942 | 108.659 | 94.676 | +9.87% | -0.20% | 2.60x | 5.1 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1585.6 | 101.624 | 86.615 | +4.69% | +0.52% | 2.24x | 2.4 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 176.411 | 92.510 | 96.437 | +7.42% | -0.12% | 0.67x | 7.1 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ADA/USD | 0.135565 | 90.750 | 73.531 | +3.41% | +0.44% | 7.75x | 4.1 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.6171 | 88.572 | 85.598 | +4.49% | +0.11% | 1.24x | 1.6 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 47340.8 | 82.739 | 80.121 | +3.59% | +0.17% | 1.18x | 0.0 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.28 | 81.747 | 85.597 | +4.49% | +0.20% | 0.52x | 1.7 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79998 | 81.732 | 82.145 | +3.89% | +0.17% | 0.87x | 0.1 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.121789 | 77.839 | 76.844 | +3.17% | +0.21% | 0.99x | 0.7 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZEC/USD | 683.3 | 77.485 | 62.646 | +1.25% | -0.03% | 3.33x | 2.2 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.050198 | 74.844 | 81.039 | +4.82% | +0.41% | 0.18x | 0.7 | 2026-12-19T08:17:16.192087+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.437 | 176.411 | -0.12% | 0.67x |
| 2 | PEPE/USD | 95.742 | 4.264e-06 | +0.21% | 4.60x |
| 3 | NIGHT/USD | 94.676 | 0.03942 | -0.20% | 2.60x |
| 4 | ETH/USD | 86.615 | 1585.6 | +0.52% | 2.24x |
| 5 | SUI/USD | 85.598 | 0.6171 | +0.11% | 1.24x |
| 6 | SOL/USD | 85.597 | 60.28 | +0.20% | 0.52x |
| 7 | XRP/USD | 82.145 | 0.79998 | +0.17% | 0.87x |
| 8 | XDG/USD | 81.039 | 0.050198 | +0.41% | 0.18x |
| 9 | XBT/USD | 80.121 | 47340.8 | +0.17% | 1.18x |
| 10 | XLM/USD | 76.844 | 0.121789 | +0.21% | 0.99x |
| 11 | ADA/USD | 73.531 | 0.135565 | +0.44% | 7.75x |
| 12 | ZEC/USD | 62.646 | 683.3 | -0.03% | 3.33x |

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

- Persisted scans: 4663; predictions: 45820; observations: 2817865.
- Matured sampled outcomes across 1/6/24/48h: 135622; gap abstentions: 43795. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50463616374 · **Generation:** 4663 · **Legacy run:** 50463616374
**Main quote time:** 2026-12-19T08:17:22.123191+00:00 · **Legacy report time:** 2026-12-19T08:17:59.523256+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.264e-06 | 111.80 | +0.21% | 4.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03942 | 108.66 | -0.20% | 2.60x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD ⭐ | 1585.6 | 101.62 | +0.52% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 176.411 | 92.51 | -0.12% | 0.67x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | ADA/USD ⭐ | 0.135565 | 90.75 | +0.44% | 7.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.6171 | 88.57 | +0.11% | 1.24x | STRONG 79/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 47340.8 | 82.74 | +0.17% | 1.18x | STRONG 76/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.28 | 81.75 | +0.20% | 0.52x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79998 | 81.73 | +0.17% | 0.87x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.121789 | 77.84 | +0.21% | 0.99x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 11 | ZEC/USD | 683.3 | 77.48 | -0.03% | 3.33x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.050198 | 74.84 | +0.41% | 0.18x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1586.64 | 100.00 | +0.52% | 2.24x | 58935 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 4.262e-06 | 98.08 | +0.21% | 4.60x | 9324 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47392.2 | 97.60 | +0.17% | 1.18x | 177756 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD ⭐ | 0.135713 | 92.32 | +0.44% | 7.75x | 8910 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6176 | 91.59 | +0.11% | 1.24x | 7081 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, ETH/USD, ADA/USD, SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
