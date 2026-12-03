# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T23:04:20.917262+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47223041001
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ab695ab52628876d50e03bba602385ea4d87b56a (atomic ledger/results publication)
**Ledger generation:** 2920 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.5071 | 93.833 | 96.433 | +11.64% | -0.81% | 1.15x | 7.1 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05171 | 93.333 | 97.752 | +8.45% | +0.02% | 0.55x | 1.9 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | INJ/USD | 6.331 | 84.353 | 88.306 | +5.10% | -1.17% | 1.19x | 4.7 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5497 | 83.915 | 82.172 | +5.89% | +0.24% | 1.05x | 16.8 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8224 | 82.328 | 80.330 | +6.03% | -0.87% | 1.64x | 7.3 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.54 | 65.608 | 68.196 | +2.10% | -0.63% | 1.06x | 3.1 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.61839 | 62.807 | 58.892 | +4.82% | -0.18% | 1.48x | 23.4 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PAXG/USD | 3708.49 | 62.218 | 69.197 | +2.18% | +0.04% | 0.28x | 2.1 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.05037 | 61.050 | 53.583 | +0.78% | -0.55% | 2.02x | 4.0 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | JUP/USD | 0.23802 | 55.799 | 62.169 | +4.44% | -0.30% | 0.51x | 8.4 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3706.1 | 53.063 | 62.438 | +2.04% | -0.03% | 0.08x | 0.5 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SHX/USD | 0.003271 | 41.034 | 44.382 | +2.22% | -0.33% | 0.83x | 6.1 | 2026-12-03T23:04:12.726892+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.752 | 0.05171 | +0.02% | 0.55x |
| 2 | NEAR/USD | 96.433 | 3.5071 | -0.81% | 1.15x |
| 3 | INJ/USD | 88.306 | 6.331 | -1.17% | 1.19x |
| 4 | PEARL/USD | 82.172 | 1.5497 | +0.24% | 1.05x |
| 5 | TRUMP/USD | 80.330 | 0.8224 | -0.87% | 1.64x |
| 6 | PAXG/USD | 69.197 | 3708.49 | +0.04% | 0.28x |
| 7 | HYPE/USD | 68.196 | 65.54 | -0.63% | 1.06x |
| 8 | XAUT/USD | 62.438 | 3706.1 | -0.03% | 0.08x |
| 9 | JUP/USD | 62.169 | 0.23802 | -0.30% | 0.51x |
| 10 | MORPHO/USD | 58.892 | 1.61839 | -0.18% | 1.48x |
| 11 | HBAR/USD | 53.583 | 0.05037 | -0.55% | 2.02x |
| 12 | SHX/USD | 44.382 | 0.003271 | -0.33% | 0.83x |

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

- Persisted scans: 2920; predictions: 26721; observations: 1771241.
- Matured sampled outcomes across 1/6/24/48h: 73651; gap abstentions: 28611. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47223041001 · **Generation:** 2920 · **Legacy run:** 47223041001
**Main quote time:** 2026-12-03T23:04:20.917262+00:00 · **Legacy report time:** 2026-12-03T23:05:16.800837+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.5071 | 93.83 | -0.81% | 1.15x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.05171 | 93.33 | +0.02% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | INJ/USD | 6.331 | 84.35 | -1.17% | 1.19x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 4 | PEARL/USD | 1.5497 | 83.92 | +0.24% | 1.05x | STRONG 72/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD | 0.8224 | 82.33 | -0.87% | 1.64x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 65.54 | 65.61 | -0.63% | 1.06x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | MORPHO/USD | 1.61839 | 62.81 | -0.18% | 1.48x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 8 | PAXG/USD | 3708.49 | 62.22 | +0.04% | 0.28x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | HBAR/USD | 0.05037 | 61.05 | -0.55% | 2.02x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | JUP/USD | 0.23802 | 55.80 | -0.30% | 0.51x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XAUT/USD | 3706.1 | 53.06 | -0.03% | 0.08x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SHX/USD | 0.003271 | 41.03 | -0.33% | 0.83x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
