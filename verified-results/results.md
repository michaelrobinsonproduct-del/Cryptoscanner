# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:15:10.665877+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52766784197
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aeac0b0449ebf25d7650925349e1ad4888637c45 (atomic ledger/results publication)
**Ledger generation:** 5949 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 957.6 | 100.877 | 98.120 | +10.73% | +0.30% | 1.12x | 3.8 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | UNI/USD | 4.7182 | 97.920 | 80.107 | +4.54% | +0.56% | 5.26x | 6.4 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.4508 | 91.834 | 97.960 | +7.51% | +0.21% | 0.28x | 4.1 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04288 | 88.591 | 89.342 | +5.07% | -0.49% | 1.17x | 2.3 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003512 | 85.475 | 93.304 | +7.17% | -0.57% | 0.50x | 2.8 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 48788.1 | 81.430 | 66.142 | +1.59% | +0.06% | 2.95x | 0.0 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11789 | 80.217 | 77.785 | +3.74% | +0.20% | 1.14x | 6.8 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.74 | 79.993 | 64.612 | +1.48% | +0.08% | 2.82x | 1.5 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1579.91 | 76.524 | 74.099 | +2.85% | +0.04% | 1.22x | 1.6 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.53335 | 74.746 | 59.452 | +1.76% | +0.06% | 3.03x | 1.4 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75446 | 74.341 | 59.453 | +0.65% | -0.02% | 3.50x | 0.1 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1258 | 70.139 | 75.797 | +7.71% | +0.08% | 0.39x | 15.9 | 2026-12-30T14:15:04.155830+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.120 | 957.6 | +0.30% | 1.12x |
| 2 | NEAR/USD | 97.960 | 2.4508 | +0.21% | 0.28x |
| 3 | PENGU/USD | 93.304 | 0.003512 | -0.57% | 0.50x |
| 4 | NIGHT/USD | 89.342 | 0.04288 | -0.49% | 1.17x |
| 5 | UNI/USD | 80.107 | 4.7182 | +0.56% | 5.26x |
| 6 | ALGO/USD | 77.785 | 0.11789 | +0.20% | 1.14x |
| 7 | ENA/USD | 75.797 | 0.1258 | +0.08% | 0.39x |
| 8 | ETH/USD | 74.099 | 1579.91 | +0.04% | 1.22x |
| 9 | XBT/USD | 66.142 | 48788.1 | +0.06% | 2.95x |
| 10 | HYPE/USD | 64.612 | 65.74 | +0.08% | 2.82x |
| 11 | XRP/USD | 59.453 | 0.75446 | -0.02% | 3.50x |
| 12 | LINK/USD | 59.452 | 7.53335 | +0.06% | 3.03x |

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

- Persisted scans: 5949; predictions: 57418; observations: 3592680.
- Matured sampled outcomes across 1/6/24/48h: 175105; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52766784197 · **Generation:** 5949 · **Legacy run:** 52766784197
**Main quote time:** 2026-12-30T14:15:10.665877+00:00 · **Legacy report time:** 2026-12-30T14:15:55.084443+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 957.6 | 100.88 | +0.30% | 1.12x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | UNI/USD ⭐ | 4.7182 | 97.92 | +0.56% | 5.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.4508 | 91.83 | +0.21% | 0.28x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04288 | 88.59 | -0.49% | 1.17x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003512 | 85.48 | -0.57% | 0.50x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 48788.1 | 81.43 | +0.06% | 2.95x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | ALGO/USD ⭐ | 0.11789 | 80.22 | +0.20% | 1.14x | STRONG 85/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 65.74 | 79.99 | +0.08% | 2.82x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1579.91 | 76.52 | +0.04% | 1.22x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.53335 | 74.75 | +0.06% | 3.03x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.75446 | 74.34 | -0.02% | 3.50x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.1258 | 70.14 | +0.08% | 0.39x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7475 | 92.70 | +0.56% | 5.26x | 5326 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 969.86 | 86.41 | +0.30% | 1.12x | 61879 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.11796 | 83.79 | +0.20% | 1.14x | 14999 | STRONG 87/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, UNI/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
