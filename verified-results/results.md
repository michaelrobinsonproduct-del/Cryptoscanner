# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T02:10:46.866810+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51706464729
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27c5c98f24781541a9008b6f58861eab1d2ab833 (atomic ledger/results publication)
**Ledger generation:** 5333 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 388.06 | 78.881 | 60.560 | +1.02% | +0.66% | 3.43x | 3.1 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.2702 | 78.069 | 60.968 | +1.14% | +0.42% | 3.17x | 4.0 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49525.8 | 75.431 | 59.869 | +0.70% | +0.11% | 5.54x | 0.0 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5866 | 74.732 | 58.107 | +0.57% | +0.33% | 3.75x | 1.7 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.03757 | 73.788 | 68.468 | +3.47% | +0.56% | 1.25x | 8.0 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LINK/USD | 7.9694 | 73.417 | 57.826 | +0.59% | +0.12% | 6.06x | 2.2 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BAT/USD | 0.06674 | 69.815 | 67.368 | +6.56% | +0.20% | 1.15x | 19.6 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ZEC/USD | 814.33 | 61.482 | 57.326 | +0.76% | +1.02% | 0.91x | 6.0 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1569.47 | 57.371 | 59.032 | +0.58% | +0.24% | 0.72x | 0.1 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81609 | 56.472 | 59.635 | +0.70% | +0.16% | 0.60x | 0.5 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRAC/USD | 0.2393 | 55.810 | 64.120 | +11.25% | +0.08% | 0.13x | 24.9 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.120429 | 53.204 | 51.347 | +0.47% | -0.20% | 1.29x | 5.4 | 2026-12-25T02:10:40.036721+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 68.468 | 0.03757 | +0.56% | 1.25x |
| 2 | BAT/USD | 67.368 | 0.06674 | +0.20% | 1.15x |
| 3 | TRAC/USD | 64.120 | 0.2393 | +0.08% | 0.13x |
| 4 | NEAR/USD | 60.968 | 2.2702 | +0.42% | 3.17x |
| 5 | XMR/USD | 60.560 | 388.06 | +0.66% | 3.43x |
| 6 | XBT/USD | 59.869 | 49525.8 | +0.11% | 5.54x |
| 7 | XRP/USD | 59.635 | 0.81609 | +0.16% | 0.60x |
| 8 | ETH/USD | 59.032 | 1569.47 | +0.24% | 0.72x |
| 9 | SUI/USD | 58.107 | 0.5866 | +0.33% | 3.75x |
| 10 | LINK/USD | 57.826 | 7.9694 | +0.12% | 6.06x |
| 11 | ZEC/USD | 57.326 | 814.33 | +1.02% | 0.91x |
| 12 | XLM/USD | 51.347 | 0.120429 | -0.20% | 1.29x |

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

- Persisted scans: 5333; predictions: 51706; observations: 3220609.
- Matured sampled outcomes across 1/6/24/48h: 153692; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51706464729 · **Generation:** 5333 · **Legacy run:** 51706464729
**Main quote time:** 2026-12-25T02:10:46.866810+00:00 · **Legacy report time:** 2026-12-25T02:11:10.658551+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 388.06 | 78.88 | +0.66% | 3.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2702 | 78.07 | +0.42% | 3.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49525.8 | 75.43 | +0.11% | 5.54x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5866 | 74.73 | +0.33% | 3.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.03757 | 73.79 | +0.56% | 1.25x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | LINK/USD ⭐ | 7.9694 | 73.42 | +0.12% | 6.06x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | BAT/USD ⭐ | 0.06674 | 69.81 | +0.20% | 1.15x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 8 | ZEC/USD | 814.33 | 61.48 | +1.02% | 0.91x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1569.47 | 57.37 | +0.24% | 0.72x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81609 | 56.47 | +0.16% | 0.60x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRAC/USD | 0.2393 | 55.81 | +0.08% | 0.13x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 12 | XLM/USD | 0.120429 | 53.20 | -0.20% | 1.29x | WEAK 37/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03757 | 86.91 | +0.56% | 1.25x | 18921 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | BAT/USD ⭐ | 0.06674 | 72.20 | +0.20% | 1.15x | 2607 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2702 | 71.36 | +0.42% | 3.17x | 10652 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 49505.2 | 68.16 | +0.11% | 5.54x | 166983 | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD ⭐ | 7.9694 | 64.08 | +0.12% | 6.06x | 6751 | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD ⭐ | 388.06 | 62.82 | +0.66% | 3.43x | 9526 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.5866 | 60.94 | +0.33% | 3.75x | 7459 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, NEAR/USD, XBT/USD, SUI/USD, NIGHT/USD, LINK/USD, BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
