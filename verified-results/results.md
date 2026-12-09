# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T11:08:54.172576+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48287648782
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2fc7070d9e7feb589d3fd0deebf3c824b56f618f (atomic ledger/results publication)
**Ledger generation:** 3536 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.75 | 86.931 | 81.246 | +4.10% | +0.90% | 1.12x | 4.9 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.08752 | 77.995 | 70.572 | +10.48% | +1.07% | 1.21x | 21.8 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.3297 | 68.851 | 70.586 | +9.39% | -0.63% | 1.14x | 18.2 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XBT/USD | 48585 | 65.839 | 74.101 | +2.73% | -0.05% | 0.20x | 0.0 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ZEC/USD | 777.25 | 61.719 | 59.917 | +0.98% | +0.78% | 0.79x | 3.9 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.08047 | 61.320 | 66.839 | +7.32% | +0.17% | 0.36x | 19.9 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | APE/USD | 0.04211 | 59.405 | 58.395 | +4.57% | -0.07% | 1.14x | 11.9 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | LTC/USD | 35.49 | 58.159 | 64.609 | +1.57% | +0.14% | 0.28x | 2.8 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.62 | 57.604 | 64.376 | +1.58% | +0.10% | 0.27x | 3.3 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1449.79 | 57.318 | 64.837 | +1.50% | +0.19% | 0.15x | 1.3 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 353.92 | 56.874 | 65.208 | +2.04% | -0.16% | 0.25x | 8.2 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.80036 | 55.352 | 64.895 | +1.50% | -0.19% | 0.14x | 1.3 | 2026-12-09T11:08:45.725224+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.246 | 61.75 | +0.90% | 1.12x |
| 2 | XBT/USD | 74.101 | 48585 | -0.05% | 0.20x |
| 3 | ANTS/USD | 70.586 | 0.3297 | -0.63% | 1.14x |
| 4 | USELESS/USD | 70.572 | 0.08752 | +1.07% | 1.21x |
| 5 | SYRUP/USD | 66.839 | 0.08047 | +0.17% | 0.36x |
| 6 | XMR/USD | 65.208 | 353.92 | -0.16% | 0.25x |
| 7 | XRP/USD | 64.895 | 0.80036 | -0.19% | 0.14x |
| 8 | ETH/USD | 64.837 | 1449.79 | +0.19% | 0.15x |
| 9 | LTC/USD | 64.609 | 35.49 | +0.14% | 0.28x |
| 10 | SOL/USD | 64.376 | 60.62 | +0.10% | 0.27x |
| 11 | ZEC/USD | 59.917 | 777.25 | +0.78% | 0.79x |
| 12 | APE/USD | 58.395 | 0.04211 | -0.07% | 1.14x |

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

- Persisted scans: 3536; predictions: 33160; observations: 2143135.
- Matured sampled outcomes across 1/6/24/48h: 93389; gap abstentions: 35893. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48287648782 · **Generation:** 3536 · **Legacy run:** 48287648782
**Main quote time:** 2026-12-09T11:08:54.172576+00:00 · **Legacy report time:** 2026-12-09T11:09:19.391713+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.75 | 86.93 | +0.90% | 1.12x | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.08752 | 78.00 | +1.07% | 1.21x | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 3 | ANTS/USD | 0.3297 | 68.85 | -0.63% | 1.14x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 4 | XBT/USD | 48585 | 65.84 | -0.05% | 0.20x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | ZEC/USD | 777.25 | 61.72 | +0.78% | 0.79x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | SYRUP/USD | 0.08047 | 61.32 | +0.17% | 0.36x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 7 | APE/USD | 0.04211 | 59.41 | -0.07% | 1.14x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 8 | LTC/USD | 35.49 | 58.16 | +0.14% | 0.28x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.62 | 57.60 | +0.10% | 0.27x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1449.79 | 57.32 | +0.19% | 0.15x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 353.92 | 56.87 | -0.16% | 0.25x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XRP/USD | 0.80036 | 55.35 | -0.19% | 0.14x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.75 | 99.94 | +0.90% | 1.12x | 12805 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ICNT/USD | 0.2945 | 86.15 | +5.42% | 2.69x | 5213 | STRONG 88/100 | VERY_HIGH 82/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.0871 | 77.38 | +1.07% | 1.21x | 2578 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 4 | SENT/USD | 0.024352 | 61.20 | +0.28% | 1.16x | 3082 | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** HYPE/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
