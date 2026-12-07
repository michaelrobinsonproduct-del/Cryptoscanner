# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:28:35.914390+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47819765305
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 67c458463898f07318ee9a9455adc04824e9d398 (atomic ledger/results publication)
**Ledger generation:** 3388 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.663e-06 | 83.807 | 82.991 | +4.39% | +0.41% | 0.88x | 5.5 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | KAS/USD | 0.02722 | 79.472 | 65.322 | +4.33% | +0.29% | 2.27x | 11.0 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 316.86 | 73.661 | 79.323 | +6.25% | +0.03% | 0.42x | 38.8 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79235 | 73.095 | 75.184 | +3.01% | -0.16% | 0.87x | 1.8 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PONS/USD | 0.0991 | 69.720 | 61.713 | +5.88% | +0.41% | 1.60x | 20.2 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ETH/USD | 1464.03 | 69.130 | 69.394 | +2.33% | -0.12% | 1.03x | 3.8 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BCH/USD | 185.42 | 64.808 | 57.645 | +2.79% | -0.49% | 1.96x | 5.4 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.66 | 62.504 | 60.027 | +0.83% | +0.06% | 1.22x | 1.6 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122211 | 61.324 | 64.909 | +2.13% | +0.46% | 0.41x | 5.7 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 47132.5 | 59.702 | 63.700 | +1.61% | -0.07% | 0.64x | 5.1 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0494604 | 54.568 | 61.147 | +0.94% | -0.14% | 0.41x | 0.9 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.265913 | 54.487 | 59.455 | +0.80% | -0.11% | 0.56x | 1.8 | 2026-12-07T12:28:28.105635+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 82.991 | 3.663e-06 | +0.41% | 0.88x |
| 2 | XMR/USD | 79.323 | 316.86 | +0.03% | 0.42x |
| 3 | XRP/USD | 75.184 | 0.79235 | -0.16% | 0.87x |
| 4 | ETH/USD | 69.394 | 1464.03 | -0.12% | 1.03x |
| 5 | KAS/USD | 65.322 | 0.02722 | +0.29% | 2.27x |
| 6 | XLM/USD | 64.909 | 0.122211 | +0.46% | 0.41x |
| 7 | XBT/USD | 63.700 | 47132.5 | -0.07% | 0.64x |
| 8 | PONS/USD | 61.713 | 0.0991 | +0.41% | 1.60x |
| 9 | XDG/USD | 61.147 | 0.0494604 | -0.14% | 0.41x |
| 10 | SOL/USD | 60.027 | 61.66 | +0.06% | 1.22x |
| 11 | TRX/USD | 59.455 | 0.265913 | -0.11% | 0.56x |
| 12 | BCH/USD | 57.645 | 185.42 | -0.49% | 1.96x |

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

- Persisted scans: 3388; predictions: 31580; observations: 2054968.
- Matured sampled outcomes across 1/6/24/48h: 89741; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 614 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47819765305 · **Generation:** 3388 · **Legacy run:** 47819765305
**Main quote time:** 2026-12-07T12:28:35.914390+00:00 · **Legacy report time:** 2026-12-07T12:29:18.634429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.663e-06 | 83.81 | +0.41% | 0.88x | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02722 | 79.47 | +0.29% | 2.27x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XMR/USD | 316.86 | 73.66 | +0.03% | 0.42x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 4 | XRP/USD | 0.79235 | 73.10 | -0.16% | 0.87x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | PONS/USD ⭐ | 0.0991 | 69.72 | +0.41% | 1.60x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 6 | ETH/USD | 1464.03 | 69.13 | -0.12% | 1.03x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | BCH/USD | 185.42 | 64.81 | -0.49% | 1.96x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD ⭐ | 61.66 | 62.50 | +0.06% | 1.22x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.122211 | 61.32 | +0.46% | 0.41x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 47132.5 | 59.70 | -0.07% | 0.64x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0494604 | 54.57 | -0.14% | 0.41x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.265913 | 54.49 | -0.11% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02716 | 82.25 | +0.29% | 2.27x | 7401 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STX/USD | 0.2166 | 68.86 | +0.37% | 1.91x | 1772 | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | PONS/USD ⭐ | 0.0991 | 68.02 | +0.41% | 1.60x | 1920 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 4 | SOL/USD ⭐ | 61.65 | 59.62 | +0.06% | 1.22x | 49777 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** KAS/USD, PONS/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
