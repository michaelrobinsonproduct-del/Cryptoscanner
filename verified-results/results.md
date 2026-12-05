# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T05:44:49.707341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47484948544
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d4a1f2fdc335dd240d9b91a4e4d086d91c0fe8fa (atomic ledger/results publication)
**Ledger generation:** 3089 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.537 | 87.678 | 72.723 | +4.25% | -0.01% | 3.03x | 24.0 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7351 | 83.800 | 76.705 | +6.66% | +0.38% | 1.52x | 16.3 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LIGHTER/USD | 2.184 | 82.570 | 72.285 | +6.07% | -0.94% | 22.32x | 27.5 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | UNI/USD | 3.7899 | 77.453 | 65.370 | +1.91% | -0.58% | 2.53x | 6.1 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.088 | 75.609 | 74.024 | +3.53% | +0.11% | 1.10x | 11.4 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XLM/USD | 0.105837 | 72.028 | 67.389 | +2.02% | -0.44% | 1.68x | 3.5 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.06741 | 71.619 | 68.175 | +4.43% | +0.24% | 1.23x | 8.9 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04435 | 70.429 | 57.993 | +0.75% | -0.51% | 2.52x | 4.5 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.83295 | 67.689 | 67.944 | +3.67% | +0.17% | 0.89x | 3.7 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.121686 | 66.250 | 52.581 | +0.25% | -0.27% | 4.73x | 8.4 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.563 | 65.799 | 64.458 | +1.48% | -0.23% | 1.25x | 1.8 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 12 | BNB/USD | 438.84 | 64.671 | 68.164 | +2.12% | -0.16% | 0.73x | 3.4 | 2026-12-05T05:44:41.970838+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 76.705 | 0.7351 | +0.38% | 1.52x |
| 2 | ENA/USD | 74.024 | 0.088 | +0.11% | 1.10x |
| 3 | VVV/USD | 72.723 | 22.537 | -0.01% | 3.03x |
| 4 | LIGHTER/USD | 72.285 | 2.184 | -0.94% | 22.32x |
| 5 | CC/USD | 68.175 | 0.06741 | +0.24% | 1.23x |
| 6 | BNB/USD | 68.164 | 438.84 | -0.16% | 0.73x |
| 7 | DGAI/USD | 67.944 | 0.83295 | +0.17% | 0.89x |
| 8 | XLM/USD | 67.389 | 0.105837 | -0.44% | 1.68x |
| 9 | UNI/USD | 65.370 | 3.7899 | -0.58% | 2.53x |
| 10 | SUI/USD | 64.458 | 0.563 | -0.23% | 1.25x |
| 11 | HBAR/USD | 57.993 | 0.04435 | -0.51% | 2.52x |
| 12 | ADA/USD | 52.581 | 0.121686 | -0.27% | 4.73x |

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

- Persisted scans: 3089; predictions: 28067; observations: 1873381.
- Matured sampled outcomes across 1/6/24/48h: 77562; gap abstentions: 31025. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47484948544 · **Generation:** 3089 · **Legacy run:** 47484948544
**Main quote time:** 2026-12-05T05:44:49.707341+00:00 · **Legacy report time:** 2026-12-05T05:45:12.976641+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.537 | 87.68 | -0.01% | 3.03x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 2 | TRUMP/USD | 0.7351 | 83.80 | +0.38% | 1.52x | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 3 | LIGHTER/USD | 2.184 | 82.57 | -0.94% | 22.32x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 4 | UNI/USD | 3.7899 | 77.45 | -0.58% | 2.53x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.088 | 75.61 | +0.11% | 1.10x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 6 | XLM/USD | 0.105837 | 72.03 | -0.44% | 1.68x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.06741 | 71.62 | +0.24% | 1.23x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | HBAR/USD | 0.04435 | 70.43 | -0.51% | 2.52x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.83295 | 67.69 | +0.17% | 0.89x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.121686 | 66.25 | -0.27% | 4.73x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.563 | 65.80 | -0.23% | 1.25x | WEAK 43/100 | HIGH 68/100 | Watch |
| 12 | BNB/USD | 438.84 | 64.67 | -0.16% | 0.73x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD | 0.724 | 79.82 | +0.42% | 1.61x | 6901 | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.83327 | 79.68 | +0.18% | 1.05x | 41723 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
