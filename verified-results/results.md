# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:44:12.979190+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47792205424
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 86676ffca312a358407bcd4938931deb0673b596 (atomic ledger/results publication)
**Ledger generation:** 3372 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 319.94 | 106.370 | 97.029 | +7.28% | +0.77% | 1.55x | 5.9 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1505.24 | 95.903 | 90.573 | +5.21% | -0.07% | 1.57x | 1.8 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81116 | 91.211 | 92.877 | +5.46% | +0.37% | 0.65x | 0.6 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 24.812 | 90.411 | 83.907 | +5.74% | +0.96% | 1.17x | 11.7 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 48181.3 | 87.236 | 82.085 | +3.87% | -0.33% | 1.68x | 0.0 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.688e-06 | 74.992 | 87.998 | +5.10% | -2.36% | 0.88x | 5.4 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.266032 | 74.373 | 58.995 | +0.84% | +0.08% | 3.67x | 2.3 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5992 | 73.071 | 68.367 | +2.15% | -0.33% | 1.64x | 3.3 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 62.81 | 72.118 | 73.206 | +2.71% | +0.41% | 0.68x | 1.6 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | STX/USD | 0.2195 | 71.908 | 72.793 | +6.92% | -1.17% | 1.50x | 9.1 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04651 | 69.774 | 61.430 | +2.49% | -0.13% | 1.90x | 2.2 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0502979 | 67.087 | 72.871 | +2.65% | -0.16% | 0.50x | 1.4 | 2026-12-07T09:44:04.892488+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.029 | 319.94 | +0.77% | 1.55x |
| 2 | XRP/USD | 92.877 | 0.81116 | +0.37% | 0.65x |
| 3 | ETH/USD | 90.573 | 1505.24 | -0.07% | 1.57x |
| 4 | PEPE/USD | 87.998 | 3.688e-06 | -2.36% | 0.88x |
| 5 | VVV/USD | 83.907 | 24.812 | +0.96% | 1.17x |
| 6 | XBT/USD | 82.085 | 48181.3 | -0.33% | 1.68x |
| 7 | SOL/USD | 73.206 | 62.81 | +0.41% | 0.68x |
| 8 | XDG/USD | 72.871 | 0.0502979 | -0.16% | 0.50x |
| 9 | STX/USD | 72.793 | 0.2195 | -1.17% | 1.50x |
| 10 | SUI/USD | 68.367 | 0.5992 | -0.33% | 1.64x |
| 11 | NIGHT/USD | 61.430 | 0.04651 | -0.13% | 1.90x |
| 12 | TRX/USD | 58.995 | 0.266032 | +0.08% | 3.67x |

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

- Persisted scans: 3372; predictions: 31388; observations: 2045240.
- Matured sampled outcomes across 1/6/24/48h: 88973; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47792205424 · **Generation:** 3372 · **Legacy run:** 47792205424
**Main quote time:** 2026-12-07T09:44:12.979190+00:00 · **Legacy report time:** 2026-12-07T09:44:54.532842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 319.94 | 106.37 | +0.77% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1505.24 | 95.90 | -0.07% | 1.57x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.81116 | 91.21 | +0.37% | 0.65x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD ⭐ | 24.812 | 90.41 | +0.96% | 1.17x | STRONG 85/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 48181.3 | 87.24 | -0.33% | 1.68x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.688e-06 | 74.99 | -2.36% | 0.88x | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | TRX/USD | 0.266032 | 74.37 | +0.08% | 3.67x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5992 | 73.07 | -0.33% | 1.64x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 62.81 | 72.12 | +0.41% | 0.68x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | STX/USD | 0.2195 | 71.91 | -1.17% | 1.50x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | NIGHT/USD | 0.04651 | 69.77 | -0.13% | 1.90x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0502979 | 67.09 | -0.16% | 0.50x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 319.81 | 89.50 | +0.77% | 1.55x | 13023 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.794 | 85.31 | +0.96% | 1.17x | 8783 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
