# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T21:13:06.730894+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50388076341
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60ef2969445edcd2338ad3e436170fd0a0873df2 (atomic ledger/results publication)
**Ledger generation:** 4618 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.65 | 105.930 | 88.639 | +5.02% | +0.46% | 8.66x | 3.0 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.585 | 102.492 | 88.016 | +4.84% | +0.14% | 2.38x | 1.7 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00874 | 95.041 | 88.947 | +9.66% | -0.23% | 1.72x | 11.4 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 4 | VVV/USD | 27.751 | 90.506 | 95.712 | +6.38% | -0.48% | 0.72x | 7.9 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.0438 | 89.688 | 74.344 | +7.51% | +0.07% | 5.35x | 11.5 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 6 | LINK/USD | 7.68476 | 89.074 | 74.393 | +3.16% | -0.06% | 2.70x | 3.8 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | WLD/USD | 0.235 | 86.025 | 72.964 | +6.19% | -0.04% | 2.33x | 12.8 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | ETH/USD | 1494.1 | 85.310 | 83.511 | +4.09% | -0.07% | 1.22x | 0.2 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 41.89 | 83.414 | 68.653 | +2.12% | -0.05% | 3.53x | 2.4 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 10 | UNI/USD | 4.2763 | 77.576 | 81.388 | +7.62% | +0.17% | 0.53x | 6.8 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.3256 | 75.658 | 82.709 | +4.30% | -0.32% | 0.45x | 4.7 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0474186 | 73.647 | 79.081 | +3.93% | -0.21% | 0.56x | 0.0 | 2026-12-18T21:13:00.408549+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.712 | 27.751 | -0.48% | 0.72x |
| 2 | MON/USD | 88.947 | 0.00874 | -0.23% | 1.72x |
| 3 | HYPE/USD | 88.639 | 65.65 | +0.46% | 8.66x |
| 4 | SUI/USD | 88.016 | 0.585 | +0.14% | 2.38x |
| 5 | ETH/USD | 83.511 | 1494.1 | -0.07% | 1.22x |
| 6 | NEAR/USD | 82.709 | 2.3256 | -0.32% | 0.45x |
| 7 | UNI/USD | 81.388 | 4.2763 | +0.17% | 0.53x |
| 8 | XDG/USD | 79.081 | 0.0474186 | -0.21% | 0.56x |
| 9 | LINK/USD | 74.393 | 7.68476 | -0.06% | 2.70x |
| 10 | STRK/USD | 74.344 | 0.0438 | +0.07% | 5.35x |
| 11 | WLD/USD | 72.964 | 0.235 | -0.04% | 2.33x |
| 12 | LTC/USD | 68.653 | 41.89 | -0.05% | 3.53x |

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

- Persisted scans: 4618; predictions: 45280; observations: 2790775.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42383. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50388076341 · **Generation:** 4618 · **Legacy run:** 50388076341
**Main quote time:** 2026-12-18T21:13:06.730894+00:00 · **Legacy report time:** 2026-12-18T21:13:43.067711+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.65 | 105.93 | +0.46% | 8.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.585 | 102.49 | +0.14% | 2.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | MON/USD | 0.00874 | 95.04 | -0.23% | 1.72x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 4 | VVV/USD | 27.751 | 90.51 | -0.48% | 0.72x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD ⭐ | 0.0438 | 89.69 | +0.07% | 5.35x | STRONG 95/100 | HIGH 66/100 | Watch |
| 6 | LINK/USD | 7.68476 | 89.07 | -0.06% | 2.70x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | WLD/USD | 0.235 | 86.03 | -0.04% | 2.33x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 8 | ETH/USD | 1494.1 | 85.31 | -0.07% | 1.22x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 41.89 | 83.41 | -0.05% | 3.53x | STRONG 72/100 | HIGH 61/100 | Watch |
| 10 | UNI/USD | 4.2763 | 77.58 | +0.17% | 0.53x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.3256 | 75.66 | -0.32% | 0.45x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0474186 | 73.65 | -0.21% | 0.56x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.63 | 100.00 | +0.46% | 8.66x | 16416 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5844 | 100.00 | +0.14% | 2.38x | 6862 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.07651 | 89.88 | +0.34% | 2.71x | 6471 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ICNT/USD | 0.517 | 82.84 | +0.92% | 4.16x | 3908 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 5 | STRK/USD ⭐ | 0.0439 | 81.26 | +0.07% | 5.35x | 3419 | STRONG 96/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, SUI/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
