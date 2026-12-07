# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:04:29.126781+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47860818903
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5419c4563bbe8d856eddc92da8a072f2197ee9bc (atomic ledger/results publication)
**Ledger generation:** 3409 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.751 | 103.949 | 82.843 | +5.48% | +2.08% | 2.07x | 12.1 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1475.15 | 88.896 | 75.866 | +3.11% | -0.05% | 2.33x | 1.8 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 319.01 | 88.321 | 91.212 | +6.97% | -0.15% | 0.78x | 17.6 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.692e-06 | 87.119 | 86.086 | +5.22% | -1.94% | 2.07x | 10.8 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | KAS/USD | 0.02789 | 80.693 | 78.426 | +6.90% | -0.14% | 1.30x | 14.3 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79777 | 75.610 | 80.561 | +3.71% | -0.11% | 0.56x | 0.9 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 47803.3 | 73.114 | 75.010 | +3.06% | +0.00% | 0.81x | 2.8 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02523 | 68.455 | 73.913 | +7.73% | +0.08% | 0.41x | 11.9 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | BCH/USD | 188.09 | 65.670 | 68.770 | +4.27% | -0.34% | 0.86x | 6.4 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0494852 | 63.577 | 61.905 | +1.00% | -0.50% | 1.42x | 0.1 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XLM/USD | 0.122855 | 57.762 | 64.776 | +2.67% | -1.60% | 1.10x | 7.0 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.130325 | 56.457 | 59.725 | +1.11% | -0.55% | 0.95x | 6.1 | 2026-12-07T16:04:19.010890+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.212 | 319.01 | -0.15% | 0.78x |
| 2 | PEPE/USD | 86.086 | 3.692e-06 | -1.94% | 2.07x |
| 3 | VVV/USD | 82.843 | 24.751 | +2.08% | 2.07x |
| 4 | XRP/USD | 80.561 | 0.79777 | -0.11% | 0.56x |
| 5 | KAS/USD | 78.426 | 0.02789 | -0.14% | 1.30x |
| 6 | ETH/USD | 75.866 | 1475.15 | -0.05% | 2.33x |
| 7 | XBT/USD | 75.010 | 47803.3 | +0.00% | 0.81x |
| 8 | XPL/USD | 73.913 | 0.02523 | +0.08% | 0.41x |
| 9 | BCH/USD | 68.770 | 188.09 | -0.34% | 0.86x |
| 10 | XLM/USD | 64.776 | 0.122855 | -1.60% | 1.10x |
| 11 | XDG/USD | 61.905 | 0.0494852 | -0.50% | 1.42x |
| 12 | ADA/USD | 59.725 | 0.130325 | -0.55% | 0.95x |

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

- Persisted scans: 3409; predictions: 31832; observations: 2067666.
- Matured sampled outcomes across 1/6/24/48h: 90697; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 622 (sampled only; not a success-rate estimate).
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

**Writer:** 47860818903 · **Generation:** 3409 · **Legacy run:** 47860818903
**Main quote time:** 2026-12-07T16:04:29.126781+00:00 · **Legacy report time:** 2026-12-07T16:05:09.079408+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.751 | 103.95 | +2.08% | 2.07x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1475.15 | 88.90 | -0.05% | 2.33x | STRONG 84/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 319.01 | 88.32 | -0.15% | 0.78x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 4 | PEPE/USD | 3.692e-06 | 87.12 | -1.94% | 2.07x | MODERATE 69/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | KAS/USD ⭐ | 0.02789 | 80.69 | -0.14% | 1.30x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 6 | XRP/USD | 0.79777 | 75.61 | -0.11% | 0.56x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD ⭐ | 47803.3 | 73.11 | +0.00% | 0.81x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 8 | XPL/USD | 0.02523 | 68.45 | +0.08% | 0.41x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 9 | BCH/USD | 188.09 | 65.67 | -0.34% | 0.86x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0494852 | 63.58 | -0.50% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | XLM/USD | 0.122855 | 57.76 | -1.60% | 1.10x | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | ADA/USD | 0.130325 | 56.46 | -0.55% | 0.95x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.788 | 97.81 | +2.67% | 2.85x | 8799 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1474.69 | 94.20 | +0.16% | 2.75x | 54610 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 47854.4 | 88.67 | +0.19% | 1.05x | 177286 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | KAS/USD ⭐ | 0.02794 | 84.55 | +0.94% | 2.17x | 7458 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, ETH/USD, KAS/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
