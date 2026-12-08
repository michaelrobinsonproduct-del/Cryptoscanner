# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:28:43.442296+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48186393626
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 423e349db703bdcb496ced0a2009e990a308c237 (atomic ledger/results publication)
**Ledger generation:** 3467 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 347.69 | 101.102 | 95.681 | +10.08% | +0.50% | 1.29x | 8.6 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.82 | 94.046 | 78.878 | +3.53% | +0.03% | 4.03x | 1.7 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 768.03 | 93.547 | 79.794 | +3.84% | -0.25% | 4.21x | 4.2 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.7e-06 | 80.001 | 65.001 | +3.06% | +0.00% | 9.15x | 5.4 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79129 | 64.059 | 58.931 | +0.57% | +0.03% | 1.50x | 0.1 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 59.88 | 58.304 | 63.403 | +1.32% | -0.07% | 0.52x | 1.7 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.9485 | 56.962 | 56.259 | +0.71% | +0.38% | 0.88x | 7.5 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0487105 | 53.624 | 54.553 | +0.35% | +0.10% | 0.85x | 4.7 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.686 | 51.315 | 52.096 | +2.14% | -0.05% | 0.95x | 3.5 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5908 | 42.408 | 49.345 | +0.36% | +0.17% | 0.22x | 3.4 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | POL/USD | 0.0608 | 40.681 | 31.563 | +0.40% | -0.20% | 2.01x | 6.6 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.269012 | 36.880 | 43.986 | +1.18% | +0.01% | 0.28x | 1.8 | 2026-12-08T23:28:35.492191+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.681 | 347.69 | +0.50% | 1.29x |
| 2 | ZEC/USD | 79.794 | 768.03 | -0.25% | 4.21x |
| 3 | HYPE/USD | 78.878 | 59.82 | +0.03% | 4.03x |
| 4 | PEPE/USD | 65.001 | 3.7e-06 | +0.00% | 9.15x |
| 5 | SOL/USD | 63.403 | 59.88 | -0.07% | 0.52x |
| 6 | XRP/USD | 58.931 | 0.79129 | +0.03% | 1.50x |
| 7 | NEAR/USD | 56.259 | 2.9485 | +0.38% | 0.88x |
| 8 | XDG/USD | 54.553 | 0.0487105 | +0.10% | 0.85x |
| 9 | AVAX/USD | 52.096 | 5.686 | -0.05% | 0.95x |
| 10 | SUI/USD | 49.345 | 0.5908 | +0.17% | 0.22x |
| 11 | TRX/USD | 43.986 | 0.269012 | +0.01% | 0.28x |
| 12 | POL/USD | 31.563 | 0.0608 | -0.20% | 2.01x |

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

- Persisted scans: 3467; predictions: 32519; observations: 2102068.
- Matured sampled outcomes across 1/6/24/48h: 92066; gap abstentions: 35094. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48186393626 · **Generation:** 3467 · **Legacy run:** 48186393626
**Main quote time:** 2026-12-08T23:28:43.442296+00:00 · **Legacy report time:** 2026-12-08T23:29:14.578480+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 347.69 | 101.10 | +0.50% | 1.29x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 59.82 | 94.05 | +0.03% | 4.03x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 768.03 | 93.55 | -0.25% | 4.21x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.7e-06 | 80.00 | +0.00% | 9.15x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.79129 | 64.06 | +0.03% | 1.50x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 59.88 | 58.30 | -0.07% | 0.52x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NEAR/USD | 2.9485 | 56.96 | +0.38% | 0.88x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0487105 | 53.62 | +0.10% | 0.85x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 9 | AVAX/USD | 5.686 | 51.31 | -0.05% | 0.95x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | SUI/USD | 0.5908 | 42.41 | +0.17% | 0.22x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | POL/USD | 0.0608 | 40.68 | -0.20% | 2.01x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD | 0.269012 | 36.88 | +0.01% | 0.28x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 347.44 | 87.66 | +0.50% | 1.29x | 11871 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | BILL/USD | 0.004247 | 79.54 | +0.42% | 2.77x | 2677 | STRONG 90/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
