# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T12:15:54.457135+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52962005667
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c903a57f247f11a3fef3dc0483709083a5db5f8 (atomic ledger/results publication)
**Ledger generation:** 6049 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003761 | 116.153 | 91.758 | +8.01% | +1.88% | 4.78x | 8.0 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1051.1 | 104.727 | 98.668 | +7.98% | -0.07% | 1.64x | 2.7 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.10614 | 101.530 | 94.813 | +9.05% | -0.47% | 1.91x | 10.4 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.6563 | 96.312 | 81.801 | +4.21% | -0.10% | 3.79x | 5.3 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | STRK/USD | 0.08237 | 96.068 | 95.143 | +11.93% | -0.47% | 1.33x | 9.7 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 71.25 | 95.923 | 99.298 | +7.68% | +0.07% | 0.63x | 1.4 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DASH/USD | 36.24 | 80.111 | 89.571 | +5.92% | -0.32% | 0.21x | 8.8 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 41.6 | 73.227 | 78.898 | +3.59% | +0.17% | 0.35x | 2.4 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1636.15 | 71.052 | 73.227 | +2.61% | -0.22% | 0.89x | 0.1 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.531 | 70.252 | 79.088 | +5.20% | -0.12% | 0.18x | 7.9 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 50931.5 | 66.794 | 68.781 | +1.97% | -0.10% | 0.85x | 0.0 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SOL/USD | 61.4 | 65.622 | 66.365 | +1.74% | +0.15% | 0.85x | 1.6 | 2026-12-31T12:15:46.891057+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.298 | 71.25 | +0.07% | 0.63x |
| 2 | ZEC/USD | 98.668 | 1051.1 | -0.07% | 1.64x |
| 3 | STRK/USD | 95.143 | 0.08237 | -0.47% | 1.33x |
| 4 | CC/USD | 94.813 | 0.10614 | -0.47% | 1.91x |
| 5 | PUMP/USD | 91.758 | 0.003761 | +1.88% | 4.78x |
| 6 | DASH/USD | 89.571 | 36.24 | -0.32% | 0.21x |
| 7 | NEAR/USD | 81.801 | 2.6563 | -0.10% | 3.79x |
| 8 | LIGHTER/USD | 79.088 | 2.531 | -0.12% | 0.18x |
| 9 | LTC/USD | 78.898 | 41.6 | +0.17% | 0.35x |
| 10 | ETH/USD | 73.227 | 1636.15 | -0.22% | 0.89x |
| 11 | XBT/USD | 68.781 | 50931.5 | -0.10% | 0.85x |
| 12 | SOL/USD | 66.365 | 61.4 | +0.15% | 0.85x |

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

- Persisted scans: 6049; predictions: 58608; observations: 3653187.
- Matured sampled outcomes across 1/6/24/48h: 180256; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1250 (sampled only; not a success-rate estimate).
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

**Writer:** 52962005667 · **Generation:** 6049 · **Legacy run:** 52962005667
**Main quote time:** 2026-12-31T12:15:54.457135+00:00 · **Legacy report time:** 2026-12-31T12:16:32.959604+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003761 | 116.15 | +1.88% | 4.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 1051.1 | 104.73 | -0.07% | 1.64x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.10614 | 101.53 | -0.47% | 1.91x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 4 | NEAR/USD | 2.6563 | 96.31 | -0.10% | 3.79x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | STRK/USD | 0.08237 | 96.07 | -0.47% | 1.33x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 71.25 | 95.92 | +0.07% | 0.63x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | DASH/USD | 36.24 | 80.11 | -0.32% | 0.21x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 41.6 | 73.23 | +0.17% | 0.35x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1636.15 | 71.05 | -0.22% | 0.89x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | LIGHTER/USD | 2.531 | 70.25 | -0.12% | 0.18x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 50931.5 | 66.79 | -0.10% | 0.85x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | SOL/USD | 61.4 | 65.62 | +0.15% | 0.85x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003769 | 96.11 | +1.88% | 4.78x | 6860 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ACU/USD | 0.1113 | 78.40 | +0.27% | 1.96x | 18275 | STRONG 79/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
