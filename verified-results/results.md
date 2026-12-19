# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T14:32:24.437654+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50498593106
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d68427c9384294b2925e4094bad4148a54e18df (atomic ledger/results publication)
**Ledger generation:** 4689 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.657 | 112.565 | 98.579 | +8.79% | -0.20% | 7.99x | 2.8 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.168e-06 | 105.369 | 89.890 | +5.28% | +0.10% | 3.29x | 2.4 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 374.26 | 102.087 | 85.251 | +4.55% | +0.37% | 5.91x | 3.2 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.0384 | 91.644 | 92.888 | +7.02% | +0.42% | 0.67x | 2.6 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04913 | 90.905 | 75.805 | +6.92% | +0.66% | 2.18x | 2.0 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.608 | 89.637 | 74.801 | +2.95% | -0.03% | 4.84x | 1.6 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1561.3 | 88.544 | 76.551 | +3.08% | -0.03% | 2.21x | 0.1 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0499443 | 84.413 | 78.156 | +4.29% | -0.20% | 1.72x | 0.5 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2575 | 83.956 | 82.138 | +9.76% | +0.47% | 0.95x | 7.8 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.133888 | 81.566 | 65.871 | +2.13% | +0.14% | 7.15x | 0.2 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79759 | 78.512 | 79.659 | +3.58% | +0.25% | 0.76x | 0.8 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 60.28 | 77.496 | 85.597 | +4.49% | +0.12% | 0.13x | 1.7 | 2026-12-19T14:32:18.199775+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.579 | 178.657 | -0.20% | 7.99x |
| 2 | NIGHT/USD | 92.888 | 0.0384 | +0.42% | 0.67x |
| 3 | PEPE/USD | 89.890 | 4.168e-06 | +0.10% | 3.29x |
| 4 | SOL/USD | 85.597 | 60.28 | +0.12% | 0.13x |
| 5 | XMR/USD | 85.251 | 374.26 | +0.37% | 5.91x |
| 6 | WLD/USD | 82.138 | 0.2575 | +0.47% | 0.95x |
| 7 | XRP/USD | 79.659 | 0.79759 | +0.25% | 0.76x |
| 8 | XDG/USD | 78.156 | 0.0499443 | -0.20% | 1.72x |
| 9 | ETH/USD | 76.551 | 1561.3 | -0.03% | 2.21x |
| 10 | SKY/USD | 75.805 | 0.04913 | +0.66% | 2.18x |
| 11 | SUI/USD | 74.801 | 0.608 | -0.03% | 4.84x |
| 12 | ADA/USD | 65.871 | 0.133888 | +0.14% | 7.15x |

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

- Persisted scans: 4689; predictions: 46132; observations: 2833502.
- Matured sampled outcomes across 1/6/24/48h: 136234; gap abstentions: 44357. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50498593106 · **Generation:** 4689 · **Legacy run:** 50498593106
**Main quote time:** 2026-12-19T14:32:24.437654+00:00 · **Legacy report time:** 2026-12-19T14:33:02.548873+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.657 | 112.57 | -0.20% | 7.99x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 4.168e-06 | 105.37 | +0.10% | 3.29x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 374.26 | 102.09 | +0.37% | 5.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.0384 | 91.64 | +0.42% | 0.67x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | SKY/USD | 0.04913 | 90.91 | +0.66% | 2.18x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | SUI/USD | 0.608 | 89.64 | -0.03% | 4.84x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1561.3 | 88.54 | -0.03% | 2.21x | STRONG 74/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0499443 | 84.41 | -0.20% | 1.72x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | WLD/USD | 0.2575 | 83.96 | +0.47% | 0.95x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.133888 | 81.57 | +0.14% | 7.15x | STRONG 86/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.79759 | 78.51 | +0.25% | 0.76x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 60.28 | 77.50 | +0.12% | 0.13x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.168e-06 | 100.00 | +0.10% | 3.29x | 11138 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 374.37 | 94.13 | +0.37% | 5.91x | 11202 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BCH/USD | 185.4 | 86.29 | +0.59% | 9.15x | 2394 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 4 | ENA/USD | 0.1249 | 83.17 | +0.40% | 2.29x | 5223 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
