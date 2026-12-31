# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T18:50:40.903123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53019347938
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce0baab3d44154720f495d829e4e666b74826edc (atomic ledger/results publication)
**Ledger generation:** 6077 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1023.28 | 95.441 | 88.540 | +5.13% | +0.25% | 1.56x | 4.7 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.07582 | 89.781 | 71.596 | +3.03% | +0.64% | 4.00x | 9.2 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.91 | 87.725 | 93.850 | +5.65% | +0.17% | 0.30x | 1.4 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003622 | 70.229 | 73.847 | +4.02% | +0.17% | 0.56x | 11.1 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.09924 | 69.848 | 66.216 | +1.96% | -0.32% | 1.52x | 5.0 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ACU/USD | 0.112 | 66.802 | 69.987 | +6.57% | +0.81% | 0.28x | 17.9 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | PAXG/USD | 3550.86 | 60.889 | 50.014 | +1.25% | -0.30% | 2.24x | 1.7 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | FIGHT/USD | 0.01747 | 52.828 | 48.133 | +3.56% | +2.04% | 0.45x | 17.2 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ATOM/USD | 0.952 | 52.562 | 53.325 | +3.95% | -0.06% | 0.96x | 13.7 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | QNT/USD | 113.85 | 36.222 | 43.297 | +0.43% | -0.29% | 0.44x | 7.0 | 2026-12-31T18:50:35.029147+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 93.850 | 69.91 | +0.17% | 0.30x |
| 2 | ZEC/USD | 88.540 | 1023.28 | +0.25% | 1.56x |
| 3 | PUMP/USD | 73.847 | 0.003622 | +0.17% | 0.56x |
| 4 | STRK/USD | 71.596 | 0.07582 | +0.64% | 4.00x |
| 5 | ACU/USD | 69.987 | 0.112 | +0.81% | 0.28x |
| 6 | CC/USD | 66.216 | 0.09924 | -0.32% | 1.52x |
| 7 | ATOM/USD | 53.325 | 0.952 | -0.06% | 0.96x |
| 8 | PAXG/USD | 50.014 | 3550.86 | -0.30% | 2.24x |
| 9 | FIGHT/USD | 48.133 | 0.01747 | +2.04% | 0.45x |
| 10 | QNT/USD | 43.297 | 113.85 | -0.29% | 0.44x |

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

- Persisted scans: 6077; predictions: 58930; observations: 3670131.
- Matured sampled outcomes across 1/6/24/48h: 181783; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1294 (sampled only; not a success-rate estimate).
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

**Writer:** 53019347938 · **Generation:** 6077 · **Legacy run:** 53019347938
**Main quote time:** 2026-12-31T18:50:40.903123+00:00 · **Legacy report time:** 2026-12-31T18:51:12.397159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1023.28 | 95.44 | +0.25% | 1.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07582 | 89.78 | +0.64% | 4.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 69.91 | 87.73 | +0.17% | 0.30x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD | 0.003622 | 70.23 | +0.17% | 0.56x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.09924 | 69.85 | -0.32% | 1.52x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | ACU/USD | 0.112 | 66.80 | +0.81% | 0.28x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 7 | PAXG/USD | 3550.86 | 60.89 | -0.30% | 2.24x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | FIGHT/USD | 0.01747 | 52.83 | +2.04% | 0.45x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 9 | ATOM/USD | 0.952 | 52.56 | -0.06% | 0.96x | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | QNT/USD | 113.85 | 36.22 | -0.29% | 0.44x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1023.47 | 90.90 | +0.25% | 1.56x | 51934 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07582 | 83.28 | +0.64% | 4.00x | 20187 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
