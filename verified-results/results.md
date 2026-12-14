# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T23:37:43.453301+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49420695812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 26182bb36d1932421053da88bda99a4720518ee4 (atomic ledger/results publication)
**Ledger generation:** 4174 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04183 | 82.249 | 76.037 | +8.90% | +1.84% | 0.70x | 26.3 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | MON/USD | 0.00728 | 79.002 | 78.972 | +7.69% | +0.69% | 0.66x | 13.7 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.08149 | 62.547 | 70.986 | +8.03% | +0.22% | 0.04x | 12.3 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | TRX/USD | 0.278064 | 44.957 | 42.890 | +0.67% | +0.09% | 1.16x | 0.0 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SYN/USD | 0.0725 | 43.182 | 55.475 | +10.52% | -0.96% | 0.25x | 41.2 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | XDC/USD | 0.02446 | 38.824 | 40.009 | +2.21% | -0.33% | 1.04x | 16.4 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.128595 | 25.215 | 29.288 | +0.42% | +0.16% | 0.51x | 21.9 | 2026-12-14T23:37:38.043243+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.972 | 0.00728 | +0.69% | 0.66x |
| 2 | STRK/USD | 76.037 | 0.04183 | +1.84% | 0.70x |
| 3 | TRUST/USD | 70.986 | 0.08149 | +0.22% | 0.04x |
| 4 | SYN/USD | 55.475 | 0.0725 | -0.96% | 0.25x |
| 5 | TRX/USD | 42.890 | 0.278064 | +0.09% | 1.16x |
| 6 | XDC/USD | 40.009 | 0.02446 | -0.33% | 1.04x |
| 7 | CAP/USD | 29.288 | 0.128595 | +0.16% | 0.51x |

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

- Persisted scans: 4174; predictions: 40119; observations: 2525094.
- Matured sampled outcomes across 1/6/24/48h: 119642; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49420695812 · **Generation:** 4174 · **Legacy run:** 49420695812
**Main quote time:** 2026-12-14T23:37:43.453301+00:00 · **Legacy report time:** 2026-12-14T23:38:08.129893+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04183 | 82.25 | +1.84% | 0.70x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 2 | MON/USD | 0.00728 | 79.00 | +0.69% | 0.66x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUST/USD | 0.08149 | 62.55 | +0.22% | 0.04x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 4 | TRX/USD ⭐ | 0.278064 | 44.96 | +0.09% | 1.16x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | SYN/USD | 0.0725 | 43.18 | -0.96% | 0.25x | WEAK 12/100 | EXTREME 100/100 | Do nothing |
| 6 | XDC/USD | 0.02446 | 38.82 | -0.33% | 1.04x | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | CAP/USD | 0.128595 | 25.22 | +0.16% | 0.51x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.278064 | 50.85 | +0.09% | 1.16x | 4156 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
