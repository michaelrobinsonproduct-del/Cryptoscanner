# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T17:11:56.377499+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51979746545
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4499aa2803327a74de9add67e27adc0ba4994575 (atomic ledger/results publication)
**Ledger generation:** 5493 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00915 | 65.367 | 64.884 | +6.40% | -1.08% | 1.59x | 21.9 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | WEAK 43/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | TAO/USD | 177.6317 | 58.214 | 66.861 | +2.25% | -0.23% | 0.25x | 7.7 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.09007 | 50.375 | 45.380 | +1.53% | +0.27% | 1.37x | 5.6 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.107483 | 42.572 | 54.636 | +2.58% | -0.53% | 0.06x | 5.0 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | KAS/USD | 0.02458 | 42.123 | 32.023 | +0.86% | -0.08% | 2.05x | 12.2 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TON/USD | 0.737 | 36.614 | 27.330 | +0.41% | +0.27% | 1.79x | 13.6 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02241 | 17.340 | 27.897 | +1.04% | -0.40% | 0.14x | 22.4 | 2026-12-26T17:11:51.328044+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 66.861 | 177.6317 | -0.23% | 0.25x |
| 2 | FUN/USD | 64.884 | 0.00915 | -1.08% | 1.59x |
| 3 | CAP/USD | 54.636 | 0.107483 | -0.53% | 0.06x |
| 4 | CC/USD | 45.380 | 0.09007 | +0.27% | 1.37x |
| 5 | KAS/USD | 32.023 | 0.02458 | -0.08% | 2.05x |
| 6 | FIGHT/USD | 27.897 | 0.02241 | -0.40% | 0.14x |
| 7 | TON/USD | 27.330 | 0.737 | +0.27% | 1.79x |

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

- Persisted scans: 5493; predictions: 53175; observations: 3317087.
- Matured sampled outcomes across 1/6/24/48h: 160340; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51979746545 · **Generation:** 5493 · **Legacy run:** 51979746545
**Main quote time:** 2026-12-26T17:11:56.377499+00:00 · **Legacy report time:** 2026-12-26T17:12:25.564714+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00915 | 65.37 | -1.08% | 1.59x | WEAK 43/100 | EXTREME 89/100 | Do nothing |
| 2 | TAO/USD | 177.6317 | 58.21 | -0.23% | 0.25x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.09007 | 50.38 | +0.27% | 1.37x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.107483 | 42.57 | -0.53% | 0.06x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | KAS/USD | 0.02458 | 42.12 | -0.08% | 2.05x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 6 | TON/USD | 0.737 | 36.61 | +0.27% | 1.79x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 7 | FIGHT/USD | 0.02241 | 17.34 | -0.40% | 0.14x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09011 | 53.78 | +0.27% | 1.37x | 9584 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
