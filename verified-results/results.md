# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T04:46:02.260494+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51725970527
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9c2b8b24c048fca66f6edd90a3b42b18b2512f2 (atomic ledger/results publication)
**Ledger generation:** 5344 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5256 | 79.452 | 70.560 | +5.82% | -1.22% | 2.65x | 5.7 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 2 | ENA/USD | 0.1331 | 67.497 | 63.558 | +1.76% | -0.37% | 1.58x | 7.5 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03752 | 65.399 | 70.565 | +3.33% | +0.32% | 0.32x | 2.7 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.39 | 61.060 | 56.473 | +0.33% | +0.10% | 1.41x | 1.6 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 387.73 | 54.074 | 55.959 | +0.93% | +0.06% | 0.78x | 11.1 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XLM/USD | 0.120246 | 52.071 | 50.994 | +0.32% | +0.23% | 0.99x | 4.1 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CC/USD | 0.08368 | 47.555 | 44.836 | +1.43% | +0.06% | 1.24x | 1.2 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 8 | UNI/USD | 4.5264 | 45.129 | 48.968 | +1.74% | +0.30% | 0.46x | 4.4 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.096249 | 23.039 | 31.619 | +0.42% | -0.12% | 0.20x | 12.7 | 2026-12-25T04:45:53.177496+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 70.565 | 0.03752 | +0.32% | 0.32x |
| 2 | ANTS/USD | 70.560 | 0.5256 | -1.22% | 2.65x |
| 3 | ENA/USD | 63.558 | 0.1331 | -0.37% | 1.58x |
| 4 | SOL/USD | 56.473 | 61.39 | +0.10% | 1.41x |
| 5 | XMR/USD | 55.959 | 387.73 | +0.06% | 0.78x |
| 6 | XLM/USD | 50.994 | 0.120246 | +0.23% | 0.99x |
| 7 | UNI/USD | 48.968 | 4.5264 | +0.30% | 0.46x |
| 8 | CC/USD | 44.836 | 0.08368 | +0.06% | 1.24x |
| 9 | CAP/USD | 31.619 | 0.096249 | -0.12% | 0.20x |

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

- Persisted scans: 5344; predictions: 51830; observations: 3227242.
- Matured sampled outcomes across 1/6/24/48h: 154062; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51725970527 · **Generation:** 5344 · **Legacy run:** 51725970527
**Main quote time:** 2026-12-25T04:46:02.260494+00:00 · **Legacy report time:** 2026-12-25T04:46:28.972704+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5256 | 79.45 | -1.22% | 2.65x | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing |
| 2 | ENA/USD | 0.1331 | 67.50 | -0.37% | 1.58x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03752 | 65.40 | +0.32% | 0.32x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD ⭐ | 61.39 | 61.06 | +0.10% | 1.41x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 387.73 | 54.07 | +0.06% | 0.78x | WEAK 42/100 | HIGH 68/100 | Watch |
| 6 | XLM/USD | 0.120246 | 52.07 | +0.23% | 0.99x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 7 | CC/USD ⭐ | 0.08368 | 47.56 | +0.06% | 1.24x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 8 | UNI/USD | 4.5264 | 45.13 | +0.30% | 0.46x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.096249 | 23.04 | -0.12% | 0.20x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1563.7 | 62.69 | +0.10% | 5.65x | 53489 | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 49270.4 | 58.52 | +0.14% | 2.00x | 170059 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 61.39 | 54.60 | +0.10% | 1.41x | 33359 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.08368 | 53.78 | +0.06% | 1.24x | 6446 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SOL/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
