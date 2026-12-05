# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T04:45:59.991070+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47479812068
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1329598e75bfb5e06930dd7f23b2808cf8c3db13 (atomic ledger/results publication)
**Ledger generation:** 3084 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.8032 | 81.967 | 68.016 | +2.27% | -0.21% | 3.41x | 5.8 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02076 | 71.268 | 59.846 | +5.76% | +1.85% | 1.22x | 24.1 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | LTC/USD | 34.21 | 70.092 | 63.938 | +1.69% | -0.44% | 1.83x | 5.8 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7275 | 68.485 | 67.936 | +5.56% | -0.08% | 1.10x | 22.0 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.06636 | 63.198 | 58.386 | +2.80% | -0.06% | 1.51x | 4.5 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XLM/USD | 0.105044 | 62.536 | 63.309 | +1.25% | +0.02% | 0.91x | 1.0 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002279 | 62.441 | 68.367 | +3.50% | -0.91% | 0.86x | 13.2 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | HBAR/USD | 0.04459 | 60.398 | 62.943 | +1.29% | -0.51% | 1.00x | 2.2 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | MON/USD | 0.00803 | 58.557 | 61.834 | +4.97% | +0.00% | 0.67x | 24.9 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | BNB/USD | 433.06 | 55.929 | 59.072 | +0.78% | +0.43% | 0.47x | 2.8 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 145.1214 | 52.999 | 58.822 | +1.28% | -0.59% | 0.71x | 10.3 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.558 | 52.508 | 57.245 | +0.58% | -0.41% | 0.73x | 3.6 | 2026-12-05T04:45:51.615957+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 68.367 | 0.002279 | -0.91% | 0.86x |
| 2 | UNI/USD | 68.016 | 3.8032 | -0.21% | 3.41x |
| 3 | TRUMP/USD | 67.936 | 0.7275 | -0.08% | 1.10x |
| 4 | LTC/USD | 63.938 | 34.21 | -0.44% | 1.83x |
| 5 | XLM/USD | 63.309 | 0.105044 | +0.02% | 0.91x |
| 6 | HBAR/USD | 62.943 | 0.04459 | -0.51% | 1.00x |
| 7 | MON/USD | 61.834 | 0.00803 | +0.00% | 0.67x |
| 8 | STABLE/USD | 59.846 | 0.02076 | +1.85% | 1.22x |
| 9 | BNB/USD | 59.072 | 433.06 | +0.43% | 0.47x |
| 10 | TAO/USD | 58.822 | 145.1214 | -0.59% | 0.71x |
| 11 | CC/USD | 58.386 | 0.06636 | -0.06% | 1.51x |
| 12 | SUI/USD | 57.245 | 0.558 | -0.41% | 0.73x |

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

- Persisted scans: 3084; predictions: 28007; observations: 1870356.
- Matured sampled outcomes across 1/6/24/48h: 77433; gap abstentions: 30953. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47479812068 · **Generation:** 3084 · **Legacy run:** 47479812068
**Main quote time:** 2026-12-05T04:45:59.991070+00:00 · **Legacy report time:** 2026-12-05T04:46:33.817583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.8032 | 81.97 | -0.21% | 3.41x | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02076 | 71.27 | +1.85% | 1.22x | STRONG 71/100 | EXTREME 86/100 | Do nothing |
| 3 | LTC/USD | 34.21 | 70.09 | -0.44% | 1.83x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD | 0.7275 | 68.49 | -0.08% | 1.10x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CC/USD | 0.06636 | 63.20 | -0.06% | 1.51x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | XLM/USD | 0.105044 | 62.54 | +0.02% | 0.91x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 7 | PUMP/USD | 0.002279 | 62.44 | -0.91% | 0.86x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | HBAR/USD | 0.04459 | 60.40 | -0.51% | 1.00x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | MON/USD | 0.00803 | 58.56 | +0.00% | 0.67x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | BNB/USD | 433.06 | 55.93 | +0.43% | 0.47x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 145.1214 | 53.00 | -0.59% | 0.71x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SUI/USD | 0.558 | 52.51 | -0.41% | 0.73x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPX/USD | 0.235 | 81.96 | +0.21% | 5.31x | 3378 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02071 | 77.35 | +1.85% | 1.22x | 5537 | MODERATE 69/100 | EXTREME 96/100 | Do nothing |

**Same-run overlap:** STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
