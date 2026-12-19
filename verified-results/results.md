# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T02:57:39.516464+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50433924876
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 47f85a2086c577774decc3974e7531419a9b8f57 (atomic ledger/results publication)
**Ledger generation:** 4641 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03793 | 84.244 | 87.005 | +5.71% | -0.52% | 0.99x | 2.6 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.19e-06 | 83.165 | 88.614 | +5.83% | -0.17% | 0.54x | 2.4 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1579 | 78.115 | 73.025 | +11.28% | +0.32% | 1.35x | 6.3 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ETH/USD | 1555.34 | 76.350 | 73.797 | +2.69% | -0.84% | 1.68x | 0.1 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4437 | 72.150 | 79.012 | +3.81% | -0.43% | 0.53x | 5.3 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 46793.3 | 70.768 | 71.734 | +2.39% | -0.44% | 1.13x | 0.0 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.120767 | 70.164 | 68.502 | +2.31% | +0.12% | 1.11x | 5.3 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 169.1379 | 66.034 | 73.379 | +2.99% | -0.43% | 0.48x | 5.1 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.0988 | 64.647 | 72.141 | +7.25% | -1.37% | 0.94x | 21.2 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0494448 | 64.614 | 68.040 | +3.25% | -0.75% | 1.03x | 1.3 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 59.31 | 62.888 | 73.814 | +2.81% | -0.30% | 0.06x | 1.7 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78809 | 61.924 | 71.335 | +2.34% | -0.48% | 0.30x | 0.1 | 2026-12-19T02:57:31.480101+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 88.614 | 4.19e-06 | -0.17% | 0.54x |
| 2 | NIGHT/USD | 87.005 | 0.03793 | -0.52% | 0.99x |
| 3 | NEAR/USD | 79.012 | 2.4437 | -0.43% | 0.53x |
| 4 | SOL/USD | 73.814 | 59.31 | -0.30% | 0.06x |
| 5 | ETH/USD | 73.797 | 1555.34 | -0.84% | 1.68x |
| 6 | TAO/USD | 73.379 | 169.1379 | -0.43% | 0.48x |
| 7 | PONS/USD | 73.025 | 0.1579 | +0.32% | 1.35x |
| 8 | USELESS/USD | 72.141 | 0.0988 | -1.37% | 0.94x |
| 9 | XBT/USD | 71.734 | 46793.3 | -0.44% | 1.13x |
| 10 | XRP/USD | 71.335 | 0.78809 | -0.48% | 0.30x |
| 11 | XLM/USD | 68.502 | 0.120767 | +0.12% | 1.11x |
| 12 | XDG/USD | 68.040 | 0.0494448 | -0.75% | 1.03x |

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

- Persisted scans: 4641; predictions: 45556; observations: 2804621.
- Matured sampled outcomes across 1/6/24/48h: 135106; gap abstentions: 43246. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50433924876 · **Generation:** 4641 · **Legacy run:** 50433924876
**Main quote time:** 2026-12-19T02:57:39.516464+00:00 · **Legacy report time:** 2026-12-19T02:58:10.786558+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03793 | 84.24 | -0.52% | 0.99x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD | 4.19e-06 | 83.16 | -0.17% | 0.54x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1579 | 78.12 | +0.32% | 1.35x | STRONG 94/100 | HIGH 67/100 | Watch |
| 4 | ETH/USD | 1555.34 | 76.35 | -0.84% | 1.68x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.4437 | 72.15 | -0.43% | 0.53x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 46793.3 | 70.77 | -0.44% | 1.13x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD | 0.120767 | 70.16 | +0.12% | 1.11x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 169.1379 | 66.03 | -0.43% | 0.48x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | USELESS/USD | 0.0988 | 64.65 | -1.37% | 0.94x | WEAK 27/100 | VERY_HIGH 84/100 | Do nothing |
| 10 | XDG/USD | 0.0494448 | 64.61 | -0.75% | 1.03x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 59.31 | 62.89 | -0.30% | 0.06x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.78809 | 61.92 | -0.48% | 0.30x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1582 | 73.07 | +0.32% | 1.35x | 3864 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
