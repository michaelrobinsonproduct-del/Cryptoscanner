# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T07:31:11.781940+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53106568497
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ad1186bf18a2e91833399b4ee95606b9fdccd26 (atomic ledger/results publication)
**Ledger generation:** 6129 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00932 | 83.922 | 72.801 | +7.62% | +0.54% | 1.84x | 21.5 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2413 | 81.831 | 77.145 | +6.96% | +2.03% | 0.45x | 8.3 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04283 | 80.102 | 86.683 | +5.57% | -0.07% | 0.38x | 2.3 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.7411 | 67.102 | 57.073 | +0.32% | -0.08% | 2.04x | 0.3 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0464139 | 65.868 | 51.372 | +0.75% | -0.10% | 6.08x | 1.2 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ADA/USD | 0.125372 | 62.184 | 57.873 | +0.62% | -0.04% | 1.45x | 3.0 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.565 | 61.092 | 71.246 | +2.71% | -0.43% | 0.20x | 5.5 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TAO/USD | 153.6847 | 59.922 | 57.971 | +0.78% | +0.05% | 1.17x | 4.9 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | STRK/USD | 0.07893 | 58.784 | 61.710 | +2.32% | +1.01% | 0.20x | 19.1 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | VVV/USD | 35.335 | 57.399 | 62.211 | +1.72% | +0.28% | 0.38x | 8.2 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 60.06 | 53.749 | 58.035 | +0.55% | -0.10% | 0.62x | 1.7 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 1016.49 | 52.524 | 57.389 | +0.53% | -0.19% | 0.61x | 2.7 | 2027-01-01T07:31:05.330873+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.683 | 0.04283 | -0.07% | 0.38x |
| 2 | WLD/USD | 77.145 | 0.2413 | +2.03% | 0.45x |
| 3 | MON/USD | 72.801 | 0.00932 | +0.54% | 1.84x |
| 4 | NEAR/USD | 71.246 | 2.565 | -0.43% | 0.20x |
| 5 | VVV/USD | 62.211 | 35.335 | +0.28% | 0.38x |
| 6 | STRK/USD | 61.710 | 0.07893 | +1.01% | 0.20x |
| 7 | SOL/USD | 58.035 | 60.06 | -0.10% | 0.62x |
| 8 | TAO/USD | 57.971 | 153.6847 | +0.05% | 1.17x |
| 9 | ADA/USD | 57.873 | 0.125372 | -0.04% | 1.45x |
| 10 | ZEC/USD | 57.389 | 1016.49 | -0.19% | 0.61x |
| 11 | XRP/USD | 57.073 | 0.7411 | -0.08% | 2.04x |
| 12 | XDG/USD | 51.372 | 0.0464139 | -0.10% | 6.08x |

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

- Persisted scans: 6129; predictions: 59439; observations: 3701616.
- Matured sampled outcomes across 1/6/24/48h: 184346; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1389 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53106568497 · **Generation:** 6129 · **Legacy run:** 53106568497
**Main quote time:** 2027-01-01T07:31:11.781940+00:00 · **Legacy report time:** 2027-01-01T07:31:47.430688+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00932 | 83.92 | +0.54% | 1.84x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | WLD/USD | 0.2413 | 81.83 | +2.03% | 0.45x | STRONG 71/100 | VERY_HIGH 75/100 | Watch |
| 3 | NIGHT/USD | 0.04283 | 80.10 | -0.07% | 0.38x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.7411 | 67.10 | -0.08% | 2.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0464139 | 65.87 | -0.10% | 6.08x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | ADA/USD | 0.125372 | 62.18 | -0.04% | 1.45x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.565 | 61.09 | -0.43% | 0.20x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | TAO/USD | 153.6847 | 59.92 | +0.05% | 1.17x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | STRK/USD | 0.07893 | 58.78 | +1.01% | 0.20x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 10 | VVV/USD | 35.335 | 57.40 | +0.28% | 0.38x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 60.06 | 53.75 | -0.10% | 0.62x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ZEC/USD | 1016.49 | 52.52 | -0.19% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00932 | 80.11 | +0.54% | 1.84x | 5275 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | DOT/USD | 0.5317 | 64.53 | +0.26% | 1.61x | 8109 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.13824 | 62.18 | +0.09% | 1.08x | 8935 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
