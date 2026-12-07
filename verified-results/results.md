# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:03:44.777955+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47760317140
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** dd7a9fbabcf989d7d29e785cb48e94db640c72bd (atomic ledger/results publication)
**Ledger generation:** 3350 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.834 | 80.777 | 85.632 | +5.83% | +0.70% | 0.17x | 5.6 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 303.25 | 77.972 | 62.823 | +1.68% | +0.03% | 3.11x | 7.9 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1487.3 | 75.841 | 82.659 | +3.96% | +0.13% | 0.25x | 0.1 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 47892.4 | 74.574 | 77.725 | +3.25% | +0.50% | 0.43x | 0.0 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04676 | 70.237 | 63.419 | +3.04% | +0.69% | 1.34x | 6.4 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78399 | 68.238 | 67.885 | +1.92% | +0.17% | 0.95x | 1.1 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.583e-06 | 66.262 | 65.570 | +2.11% | -0.14% | 1.14x | 8.4 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0497485 | 62.358 | 62.552 | +1.53% | +0.17% | 0.90x | 6.4 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BNB/USD | 461.73 | 62.302 | 46.476 | +0.79% | +0.17% | 2.50x | 3.0 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 35.18 | 61.894 | 63.671 | +1.44% | -0.28% | 0.96x | 2.8 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LINK/USD | 7.64591 | 58.586 | 60.579 | +1.34% | -0.02% | 0.81x | 7.6 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.26509 | 57.471 | 53.372 | +0.49% | +0.08% | 1.37x | 3.8 | 2026-12-07T06:03:36.471104+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 85.632 | 24.834 | +0.70% | 0.17x |
| 2 | ETH/USD | 82.659 | 1487.3 | +0.13% | 0.25x |
| 3 | XBT/USD | 77.725 | 47892.4 | +0.50% | 0.43x |
| 4 | XRP/USD | 67.885 | 0.78399 | +0.17% | 0.95x |
| 5 | PEPE/USD | 65.570 | 3.583e-06 | -0.14% | 1.14x |
| 6 | LTC/USD | 63.671 | 35.18 | -0.28% | 0.96x |
| 7 | NIGHT/USD | 63.419 | 0.04676 | +0.69% | 1.34x |
| 8 | XMR/USD | 62.823 | 303.25 | +0.03% | 3.11x |
| 9 | XDG/USD | 62.552 | 0.0497485 | +0.17% | 0.90x |
| 10 | LINK/USD | 60.579 | 7.64591 | -0.02% | 0.81x |
| 11 | TRX/USD | 53.372 | 0.26509 | +0.08% | 1.37x |
| 12 | BNB/USD | 46.476 | 461.73 | +0.17% | 2.50x |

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

- Persisted scans: 3350; predictions: 31124; observations: 2031864.
- Matured sampled outcomes across 1/6/24/48h: 88014; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47760317140 · **Generation:** 3350 · **Legacy run:** 47760317140
**Main quote time:** 2026-12-07T06:03:44.777955+00:00 · **Legacy report time:** 2026-12-07T06:04:25.805566+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.834 | 80.78 | +0.70% | 0.17x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD | 303.25 | 77.97 | +0.03% | 3.11x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1487.3 | 75.84 | +0.13% | 0.25x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD | 47892.4 | 74.57 | +0.50% | 0.43x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04676 | 70.24 | +0.69% | 1.34x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.78399 | 68.24 | +0.17% | 0.95x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.583e-06 | 66.26 | -0.14% | 1.14x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0497485 | 62.36 | +0.17% | 0.90x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | BNB/USD | 461.73 | 62.30 | +0.17% | 2.50x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 35.18 | 61.89 | -0.28% | 0.96x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | LINK/USD | 7.64591 | 58.59 | -0.02% | 0.81x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.26509 | 57.47 | +0.08% | 1.37x | MODERATE 64/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04676 | 73.28 | +0.69% | 1.34x | 22138 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
