# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T21:45:55.269592+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47572431929
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 85657cee30b176b36cd8800c48030fc049edb859 (atomic ledger/results publication)
**Ledger generation:** 3169 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.04864 | 125.296 | 95.889 | +10.50% | +2.88% | 4.48x | 8.2 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.002e-06 | 97.413 | 96.668 | +7.95% | -0.53% | 1.34x | 6.7 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.11073 | 96.410 | 98.871 | +6.74% | +0.07% | 0.72x | 2.3 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 23.884 | 94.468 | 95.190 | +10.48% | +0.57% | 0.64x | 9.6 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.06862 | 91.902 | 87.784 | +6.31% | +0.96% | 0.93x | 13.1 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0895 | 86.808 | 80.861 | +5.29% | +0.79% | 1.20x | 22.4 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | SKY/USD | 0.0445 | 83.507 | 74.346 | +11.25% | +0.77% | 1.53x | 11.3 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 8 | USELESS/USD | 0.07494 | 79.122 | 75.240 | +9.50% | +1.00% | 0.89x | 18.7 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7531 | 76.134 | 77.081 | +9.27% | -0.50% | 1.16x | 8.0 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5663 | 71.547 | 67.745 | +2.07% | +0.55% | 1.11x | 3.5 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 3.8117 | 67.778 | 68.569 | +2.50% | +0.56% | 0.64x | 7.9 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.122336 | 66.106 | 57.376 | +0.79% | +0.51% | 1.62x | 6.3 | 2026-12-05T21:45:46.719049+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 98.871 | 0.11073 | +0.07% | 0.72x |
| 2 | PEPE/USD | 96.668 | 3.002e-06 | -0.53% | 1.34x |
| 3 | HBAR/USD | 95.889 | 0.04864 | +2.88% | 4.48x |
| 4 | VVV/USD | 95.190 | 23.884 | +0.57% | 0.64x |
| 5 | CC/USD | 87.784 | 0.06862 | +0.96% | 0.93x |
| 6 | ENA/USD | 80.861 | 0.0895 | +0.79% | 1.20x |
| 7 | TRUMP/USD | 77.081 | 0.7531 | -0.50% | 1.16x |
| 8 | USELESS/USD | 75.240 | 0.07494 | +1.00% | 0.89x |
| 9 | SKY/USD | 74.346 | 0.0445 | +0.77% | 1.53x |
| 10 | UNI/USD | 68.569 | 3.8117 | +0.56% | 0.64x |
| 11 | SUI/USD | 67.745 | 0.5663 | +0.55% | 1.11x |
| 12 | ADA/USD | 57.376 | 0.122336 | +0.51% | 1.62x |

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

- Persisted scans: 3169; predictions: 28990; observations: 1921929.
- Matured sampled outcomes across 1/6/24/48h: 80674; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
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

**Writer:** 47572431929 · **Generation:** 3169 · **Legacy run:** 47572431929
**Main quote time:** 2026-12-05T21:45:55.269592+00:00 · **Legacy report time:** 2026-12-05T21:46:32.217324+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04864 | 125.30 | +2.88% | 4.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.002e-06 | 97.41 | -0.53% | 1.34x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.11073 | 96.41 | +0.07% | 0.72x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 23.884 | 94.47 | +0.57% | 0.64x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.06862 | 91.90 | +0.96% | 0.93x | STRONG 71/100 | HIGH 68/100 | Watch |
| 6 | ENA/USD ⭐ | 0.0895 | 86.81 | +0.79% | 1.20x | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 7 | SKY/USD ⭐ | 0.0445 | 83.51 | +0.77% | 1.53x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 8 | USELESS/USD | 0.07494 | 79.12 | +1.00% | 0.89x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 9 | TRUMP/USD | 0.7531 | 76.13 | -0.50% | 1.16x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 10 | SUI/USD ⭐ | 0.5663 | 71.55 | +0.55% | 1.11x | STRONG 81/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 3.8117 | 67.78 | +0.56% | 0.64x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.122336 | 66.11 | +0.51% | 1.62x | STRONG 78/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04864 | 100.00 | +2.88% | 4.48x | 35269 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.0895 | 88.17 | +0.79% | 1.20x | 10807 | STRONG 84/100 | HIGH 68/100 | Watch |
| 3 | ATOM/USD | 0.9964 | 83.30 | +1.01% | 2.82x | 4983 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | WIF/USD | 0.1204 | 82.64 | +0.84% | 2.85x | 3186 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04443 | 77.41 | +0.77% | 1.53x | 5507 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5663 | 75.41 | +0.55% | 1.11x | 35507 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HBAR/USD, ENA/USD, SKY/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
