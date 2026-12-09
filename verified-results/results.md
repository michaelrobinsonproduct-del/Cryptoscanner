# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:13:45.833007+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48202381445
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8158ae66e94c6ab2cbf9d6f771c2786ea4200487 (atomic ledger/results publication)
**Ledger generation:** 3478 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04166 | 65.110 | 55.943 | +3.45% | +1.12% | 1.36x | 2.4 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 2 | XBT/USD | 47422 | 60.895 | 56.887 | +0.27% | -0.27% | 1.54x | 0.0 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 59.83 | 49.109 | 55.924 | +0.25% | -0.28% | 0.46x | 1.7 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | FUN/USD | 0.01044 | 44.140 | 32.002 | +0.87% | -0.57% | 3.31x | 9.6 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1112 | 40.916 | 51.058 | +1.37% | -0.89% | 0.43x | 27.0 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | INJ/USD | 5.105 | 38.820 | 40.022 | +0.77% | -0.16% | 0.96x | 7.8 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00758 | 38.157 | 23.157 | +0.26% | +0.00% | 2.93x | 26.4 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XCN/USD | 0.002706 | 19.983 | 28.576 | +0.63% | -0.26% | 0.27x | 14.8 | 2026-12-09T01:13:38.812475+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.887 | 47422 | -0.27% | 1.54x |
| 2 | APE/USD | 55.943 | 0.04166 | +1.12% | 1.36x |
| 3 | SOL/USD | 55.924 | 59.83 | -0.28% | 0.46x |
| 4 | ENA/USD | 51.058 | 0.1112 | -0.89% | 0.43x |
| 5 | INJ/USD | 40.022 | 5.105 | -0.16% | 0.96x |
| 6 | FUN/USD | 32.002 | 0.01044 | -0.57% | 3.31x |
| 7 | XCN/USD | 28.576 | 0.002706 | -0.26% | 0.27x |
| 8 | MON/USD | 23.157 | 0.00758 | +0.00% | 2.93x |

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

- Persisted scans: 3478; predictions: 32640; observations: 2108591.
- Matured sampled outcomes across 1/6/24/48h: 92294; gap abstentions: 35209. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48202381445 · **Generation:** 3478 · **Legacy run:** 48202381445
**Main quote time:** 2026-12-09T01:13:45.833007+00:00 · **Legacy report time:** 2026-12-09T01:14:16.861117+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04166 | 65.11 | +1.12% | 1.36x | STRONG 88/100 | HIGH 60/100 | Watch |
| 2 | XBT/USD | 47422 | 60.89 | -0.27% | 1.54x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 59.83 | 49.11 | -0.28% | 0.46x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | FUN/USD | 0.01044 | 44.14 | -0.57% | 3.31x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 5 | ENA/USD | 0.1112 | 40.92 | -0.89% | 0.43x | WEAK 15/100 | EXTREME 88/100 | Do nothing |
| 6 | INJ/USD | 5.105 | 38.82 | -0.16% | 0.96x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 7 | MON/USD | 0.00758 | 38.16 | +0.00% | 2.93x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 8 | XCN/USD | 0.002706 | 19.98 | -0.26% | 0.27x | WEAK 10/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04157 | 67.31 | +1.12% | 1.36x | 8491 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | AUD/USD | 0.65829 | 47.43 | +0.10% | 1.06x | 5032 | MODERATE 49/100 | HIGH 62/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
