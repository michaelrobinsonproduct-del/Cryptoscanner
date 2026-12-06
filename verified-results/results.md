# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T00:40:55.087895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47588484728
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 73f064d5b8fc2a779030e94a4de3adb35a53ca0c (atomic ledger/results publication)
**Ledger generation:** 3182 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1335.46 | 74.183 | 58.242 | +0.57% | +0.19% | 2.54x | 1.5 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HBAR/USD | 0.05477 | 73.891 | 71.735 | +2.91% | -0.04% | 1.23x | 7.3 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LTC/USD | 32.51 | 72.616 | 59.324 | +0.84% | +0.46% | 2.10x | 3.1 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 57.27 | 70.684 | 63.039 | +1.27% | +0.60% | 1.47x | 1.7 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 59.26 | 70.132 | 60.474 | +0.90% | +0.08% | 1.92x | 1.7 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.06989 | 68.860 | 53.359 | +0.92% | +0.10% | 7.09x | 2.9 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XLM/USD | 0.11916 | 65.441 | 64.051 | +1.54% | +0.70% | 0.79x | 3.4 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 251.69 | 65.343 | 61.601 | +1.68% | +0.38% | 1.19x | 10.3 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 9 | BCH/USD | 158.43 | 57.155 | 40.985 | +0.36% | +0.23% | 2.58x | 12.6 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 43142.8 | 56.282 | 56.801 | +0.27% | +0.12% | 0.89x | 0.1 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5656 | 55.668 | 58.974 | +0.82% | +0.39% | 0.47x | 3.5 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 427.08 | 52.941 | 55.655 | +0.55% | +0.18% | 0.64x | 2.8 | 2026-12-06T00:40:46.204317+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HBAR/USD | 71.735 | 0.05477 | -0.04% | 1.23x |
| 2 | XLM/USD | 64.051 | 0.11916 | +0.70% | 0.79x |
| 3 | SOL/USD | 63.039 | 57.27 | +0.60% | 1.47x |
| 4 | XMR/USD | 61.601 | 251.69 | +0.38% | 1.19x |
| 5 | HYPE/USD | 60.474 | 59.26 | +0.08% | 1.92x |
| 6 | LTC/USD | 59.324 | 32.51 | +0.46% | 2.10x |
| 7 | SUI/USD | 58.974 | 0.5656 | +0.39% | 0.47x |
| 8 | ETH/USD | 58.242 | 1335.46 | +0.19% | 2.54x |
| 9 | XBT/USD | 56.801 | 43142.8 | +0.12% | 0.89x |
| 10 | BNB/USD | 55.655 | 427.08 | +0.18% | 0.64x |
| 11 | CC/USD | 53.359 | 0.06989 | +0.10% | 7.09x |
| 12 | BCH/USD | 40.985 | 158.43 | +0.23% | 2.58x |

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

- Persisted scans: 3182; predictions: 29145; observations: 1929820.
- Matured sampled outcomes across 1/6/24/48h: 81257; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 440 (sampled only; not a success-rate estimate).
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

**Writer:** 47588484728 · **Generation:** 3182 · **Legacy run:** 47588484728
**Main quote time:** 2026-12-06T00:40:55.087895+00:00 · **Legacy report time:** 2026-12-06T00:41:27.598948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1335.46 | 74.18 | +0.19% | 2.54x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | HBAR/USD | 0.05477 | 73.89 | -0.04% | 1.23x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | LTC/USD | 32.51 | 72.62 | +0.46% | 2.10x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 57.27 | 70.68 | +0.60% | 1.47x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 59.26 | 70.13 | +0.08% | 1.92x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.06989 | 68.86 | +0.10% | 7.09x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD | 0.11916 | 65.44 | +0.70% | 0.79x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD ⭐ | 251.69 | 65.34 | +0.38% | 1.19x | STRONG 73/100 | HIGH 68/100 | Watch |
| 9 | BCH/USD | 158.43 | 57.16 | +0.23% | 2.58x | STRONG 79/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 43142.8 | 56.28 | +0.12% | 0.89x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.5656 | 55.67 | +0.39% | 0.47x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 427.08 | 52.94 | +0.18% | 0.64x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.29 | 67.87 | +0.60% | 1.47x | 81952 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1335.79 | 64.09 | +0.19% | 2.54x | 104889 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 252.11 | 61.08 | +0.38% | 1.19x | 16526 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD ⭐ | 59.31 | 61.06 | +0.08% | 1.92x | 63547 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, SOL/USD, HYPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
