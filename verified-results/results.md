# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:19:13.810911+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48184729565
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f8816146e5f716378abaf098600c62fe2e5a0e4b (atomic ledger/results publication)
**Ledger generation:** 3466 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 350 | 101.424 | 97.856 | +10.82% | +0.70% | 1.01x | 4.3 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 770.29 | 100.066 | 81.552 | +4.15% | +0.70% | 2.99x | 4.9 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 60 | 95.647 | 80.229 | +3.84% | +0.08% | 3.04x | 3.3 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.72e-06 | 83.083 | 69.023 | +3.62% | -0.19% | 3.96x | 5.4 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.3035 | 67.665 | 73.594 | +10.16% | -0.10% | 0.46x | 9.9 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SOL/USD | 60.09 | 60.261 | 65.894 | +1.68% | -0.02% | 0.45x | 1.7 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XDG/USD | 0.048835 | 58.375 | 58.966 | +0.61% | +0.07% | 0.91x | 0.1 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7933 | 58.176 | 60.468 | +0.83% | -0.05% | 0.80x | 0.6 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.9585 | 56.719 | 60.191 | +1.06% | +0.26% | 0.52x | 4.4 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BCH/USD | 187.68 | 45.224 | 44.171 | +1.15% | -0.23% | 1.22x | 3.2 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.702 | 44.429 | 53.267 | +2.42% | -0.33% | 0.28x | 5.3 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.591 | 43.310 | 50.589 | +0.39% | -0.05% | 0.30x | 1.7 | 2026-12-08T23:19:04.589289+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.856 | 350 | +0.70% | 1.01x |
| 2 | ZEC/USD | 81.552 | 770.29 | +0.70% | 2.99x |
| 3 | HYPE/USD | 80.229 | 60 | +0.08% | 3.04x |
| 4 | ANTS/USD | 73.594 | 0.3035 | -0.10% | 0.46x |
| 5 | PEPE/USD | 69.023 | 3.72e-06 | -0.19% | 3.96x |
| 6 | SOL/USD | 65.894 | 60.09 | -0.02% | 0.45x |
| 7 | XRP/USD | 60.468 | 0.7933 | -0.05% | 0.80x |
| 8 | NEAR/USD | 60.191 | 2.9585 | +0.26% | 0.52x |
| 9 | XDG/USD | 58.966 | 0.048835 | +0.07% | 0.91x |
| 10 | AVAX/USD | 53.267 | 5.702 | -0.33% | 0.28x |
| 11 | SUI/USD | 50.589 | 0.591 | -0.05% | 0.30x |
| 12 | BCH/USD | 44.171 | 187.68 | -0.23% | 1.22x |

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

- Persisted scans: 3466; predictions: 32507; observations: 2101475.
- Matured sampled outcomes across 1/6/24/48h: 92054; gap abstentions: 35082. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48184729565 · **Generation:** 3466 · **Legacy run:** 48184729565
**Main quote time:** 2026-12-08T23:19:13.810911+00:00 · **Legacy report time:** 2026-12-08T23:19:47.849142+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 350 | 101.42 | +0.70% | 1.01x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 770.29 | 100.07 | +0.70% | 2.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 60 | 95.65 | +0.08% | 3.04x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.72e-06 | 83.08 | -0.19% | 3.96x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | ANTS/USD | 0.3035 | 67.66 | -0.10% | 0.46x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 6 | SOL/USD | 60.09 | 60.26 | -0.02% | 0.45x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | XDG/USD | 0.048835 | 58.38 | +0.07% | 0.91x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.7933 | 58.18 | -0.05% | 0.80x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | NEAR/USD | 2.9585 | 56.72 | +0.26% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | BCH/USD | 187.68 | 45.22 | -0.23% | 1.22x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | AVAX/USD | 5.702 | 44.43 | -0.33% | 0.28x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.591 | 43.31 | -0.05% | 0.30x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.05 | 100.00 | +0.08% | 3.04x | 13353 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 770.62 | 100.00 | +0.70% | 2.99x | 21585 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 349.83 | 87.12 | +0.70% | 1.01x | 11851 | STRONG 84/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XMR/USD, ZEC/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
