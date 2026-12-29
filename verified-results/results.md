# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T05:02:32.068462+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52452916365
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 462eb4a158417ef1e6d81b68d899e1962f96a203 (atomic ledger/results publication)
**Ledger generation:** 5757 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.0004136 | 88.596 | 58.292 | +11.25% | +3.48% | 2.29x | 37.0 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5621 | 74.826 | 60.181 | +1.10% | -0.07% | 6.03x | 1.8 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3088 | 73.555 | 57.743 | +4.93% | +0.16% | 14.55x | 16.2 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TAO/USD | 180.3315 | 70.488 | 62.878 | +1.76% | +0.28% | 1.62x | 8.9 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ALGO/USD | 0.11078 | 67.929 | 66.628 | +3.91% | +0.27% | 1.00x | 8.1 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04639 | 67.468 | 53.538 | +2.09% | -0.21% | 13.51x | 4.3 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 37.468 | 64.821 | 62.663 | +2.05% | -0.01% | 1.22x | 13.3 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2379 | 60.161 | 62.376 | +1.44% | +0.39% | 0.58x | 5.4 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 823.39 | 53.187 | 57.958 | +0.78% | -0.37% | 0.71x | 5.0 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.124735 | 49.786 | 46.892 | +1.02% | -0.20% | 1.39x | 3.8 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1577.29 | 47.568 | 56.267 | +0.27% | -0.08% | 0.17x | 1.2 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.774e-06 | 42.089 | 39.145 | +0.53% | +0.00% | 1.29x | 2.6 | 2026-12-29T05:02:24.637837+00:00 | Not calibrated | MODERATE 46/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 66.628 | 0.11078 | +0.27% | 1.00x |
| 2 | TAO/USD | 62.878 | 180.3315 | +0.28% | 1.62x |
| 3 | VVV/USD | 62.663 | 37.468 | -0.01% | 1.22x |
| 4 | NEAR/USD | 62.376 | 2.2379 | +0.39% | 0.58x |
| 5 | SUI/USD | 60.181 | 0.5621 | -0.07% | 6.03x |
| 6 | AKE/USD | 58.292 | 0.0004136 | +3.48% | 2.29x |
| 7 | ZEC/USD | 57.958 | 823.39 | -0.37% | 0.71x |
| 8 | GRASS/USD | 57.743 | 0.3088 | +0.16% | 14.55x |
| 9 | ETH/USD | 56.267 | 1577.29 | -0.08% | 0.17x |
| 10 | HBAR/USD | 53.538 | 0.04639 | -0.21% | 13.51x |
| 11 | ADA/USD | 46.892 | 0.124735 | -0.20% | 1.39x |
| 12 | PEPE/USD | 39.145 | 3.774e-06 | +0.00% | 1.29x |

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

- Persisted scans: 5757; predictions: 55193; observations: 3476605.
- Matured sampled outcomes across 1/6/24/48h: 168156; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1139 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52452916365 · **Generation:** 5757 · **Legacy run:** 52452916365
**Main quote time:** 2026-12-29T05:02:32.068462+00:00 · **Legacy report time:** 2026-12-29T05:03:04.848168+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.0004136 | 88.60 | +3.48% | 2.29x | STRONG 84/100 | VERY_HIGH 82/100 | Watch |
| 2 | SUI/USD | 0.5621 | 74.83 | -0.07% | 6.03x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3088 | 73.56 | +0.16% | 14.55x | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 4 | TAO/USD ⭐ | 180.3315 | 70.49 | +0.28% | 1.62x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD | 0.11078 | 67.93 | +0.27% | 1.00x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | HBAR/USD | 0.04639 | 67.47 | -0.21% | 13.51x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 37.468 | 64.82 | -0.01% | 1.22x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 8 | NEAR/USD | 2.2379 | 60.16 | +0.39% | 0.58x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 823.39 | 53.19 | -0.37% | 0.71x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.124735 | 49.79 | -0.20% | 1.39x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1577.29 | 47.57 | -0.08% | 0.17x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.774e-06 | 42.09 | +0.00% | 1.29x | MODERATE 46/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3088 | 64.78 | +0.16% | 14.55x | 898 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 2 | TAO/USD ⭐ | 180.1325 | 60.07 | +0.28% | 1.62x | 8731 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** GRASS/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
