# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T10:20:29.819829+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47508344883
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 82918806886b14508e0f6156b0af25dc51b10e8d (atomic ledger/results publication)
**Ledger generation:** 3114 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BNB/USD | 442.71 | 90.228 | 75.273 | +3.03% | -0.01% | 3.00x | 1.8 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.748 | 88.954 | 71.428 | +8.53% | +1.10% | 2.20x | 22.8 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | TON/USD | 0.725 | 87.755 | 71.590 | +5.53% | +0.69% | 2.27x | 13.9 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XLM/USD | 0.10738 | 74.170 | 77.311 | +3.51% | -0.25% | 0.81x | 4.5 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | UNI/USD | 3.833 | 72.887 | 72.602 | +3.07% | +0.15% | 0.95x | 7.8 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 22.55 | 72.517 | 78.941 | +4.31% | +0.12% | 0.30x | 12.4 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003518 | 72.406 | 76.292 | +10.63% | -0.54% | 0.88x | 2.8 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75834 | 71.710 | 76.245 | +3.13% | -0.00% | 0.55x | 1.3 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CC/USD | 0.06606 | 67.945 | 62.079 | +2.34% | +0.40% | 1.39x | 3.0 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04272 | 66.987 | 74.133 | +6.80% | +0.42% | 0.07x | 11.7 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.84495 | 66.552 | 68.284 | +5.16% | -0.29% | 0.97x | 24.3 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.481 | 62.263 | 58.446 | +0.88% | +0.37% | 1.20x | 5.5 | 2026-12-05T10:20:23.910025+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.941 | 22.55 | +0.12% | 0.30x |
| 2 | XLM/USD | 77.311 | 0.10738 | -0.25% | 0.81x |
| 3 | BILL/USD | 76.292 | 0.003518 | -0.54% | 0.88x |
| 4 | XRP/USD | 76.245 | 0.75834 | -0.00% | 0.55x |
| 5 | BNB/USD | 75.273 | 442.71 | -0.01% | 3.00x |
| 6 | SKY/USD | 74.133 | 0.04272 | +0.42% | 0.07x |
| 7 | UNI/USD | 72.602 | 3.833 | +0.15% | 0.95x |
| 8 | TON/USD | 71.590 | 0.725 | +0.69% | 2.27x |
| 9 | TRUMP/USD | 71.428 | 0.748 | +1.10% | 2.20x |
| 10 | DGAI/USD | 68.284 | 0.84495 | -0.29% | 0.97x |
| 11 | CC/USD | 62.079 | 0.06606 | +0.40% | 1.39x |
| 12 | AVAX/USD | 58.446 | 5.481 | +0.37% | 1.20x |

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

- Persisted scans: 3114; predictions: 28367; observations: 1888544.
- Matured sampled outcomes across 1/6/24/48h: 78290; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47508344883 · **Generation:** 3114 · **Legacy run:** 47508344883
**Main quote time:** 2026-12-05T10:20:29.819829+00:00 · **Legacy report time:** 2026-12-05T10:21:03.655341+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD | 442.71 | 90.23 | -0.01% | 3.00x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.748 | 88.95 | +1.10% | 2.20x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | TON/USD ⭐ | 0.725 | 87.75 | +0.69% | 2.27x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XLM/USD | 0.10738 | 74.17 | -0.25% | 0.81x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | UNI/USD | 3.833 | 72.89 | +0.15% | 0.95x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 22.55 | 72.52 | +0.12% | 0.30x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | BILL/USD | 0.003518 | 72.41 | -0.54% | 0.88x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 8 | XRP/USD | 0.75834 | 71.71 | -0.00% | 0.55x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | CC/USD | 0.06606 | 67.94 | +0.40% | 1.39x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | SKY/USD | 0.04272 | 66.99 | +0.42% | 0.07x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 11 | DGAI/USD | 0.84495 | 66.55 | -0.29% | 0.97x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | AVAX/USD | 5.481 | 62.26 | +0.37% | 1.20x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.725 | 83.04 | +0.69% | 2.27x | 6841 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.748 | 82.78 | +1.10% | 2.20x | 5993 | STRONG 96/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
