# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T04:52:40.730108+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48932386371
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aa93a3af51370142aeeec318b41cd538d569405d (atomic ledger/results publication)
**Ledger generation:** 3867 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AVAX/USD | 5.965 | 97.962 | 71.420 | +5.02% | +2.31% | 11.14x | 3.4 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1026 | 74.101 | 81.288 | +6.54% | +0.10% | 0.23x | 19.4 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 47633.7 | 72.257 | 65.445 | +1.49% | +0.08% | 1.64x | 0.0 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 737.12 | 71.941 | 71.719 | +2.81% | +0.51% | 0.77x | 6.0 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 58.08 | 69.220 | 63.792 | +1.38% | +0.26% | 1.41x | 1.7 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78132 | 68.487 | 61.218 | +0.93% | +0.17% | 1.64x | 0.6 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 7.28329 | 63.704 | 58.734 | +0.77% | +0.40% | 1.29x | 3.3 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | VVV/USD | 22.333 | 63.277 | 59.356 | +2.13% | +0.11% | 1.34x | 8.9 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1461.7 | 60.400 | 60.993 | +0.89% | +0.14% | 0.87x | 0.5 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TAO/USD | 148.1174 | 58.378 | 55.308 | +0.95% | +0.48% | 1.07x | 3.7 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.5844 | 55.900 | 59.053 | +0.72% | +0.01% | 0.68x | 1.9 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SYRUP/USD | 0.07062 | 55.778 | 61.445 | +5.21% | +0.11% | 0.38x | 12.8 | 2026-12-12T04:52:32.961003+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 81.288 | 0.1026 | +0.10% | 0.23x |
| 2 | ZEC/USD | 71.719 | 737.12 | +0.51% | 0.77x |
| 3 | AVAX/USD | 71.420 | 5.965 | +2.31% | 11.14x |
| 4 | XBT/USD | 65.445 | 47633.7 | +0.08% | 1.64x |
| 5 | SOL/USD | 63.792 | 58.08 | +0.26% | 1.41x |
| 6 | SYRUP/USD | 61.445 | 0.07062 | +0.11% | 0.38x |
| 7 | XRP/USD | 61.218 | 0.78132 | +0.17% | 1.64x |
| 8 | ETH/USD | 60.993 | 1461.7 | +0.14% | 0.87x |
| 9 | VVV/USD | 59.356 | 22.333 | +0.11% | 1.34x |
| 10 | NEAR/USD | 59.053 | 2.5844 | +0.01% | 0.68x |
| 11 | LINK/USD | 58.734 | 7.28329 | +0.40% | 1.29x |
| 12 | TAO/USD | 55.308 | 148.1174 | +0.48% | 1.07x |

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

- Persisted scans: 3867; predictions: 36641; observations: 2340352.
- Matured sampled outcomes across 1/6/24/48h: 105686; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 772 (sampled only; not a success-rate estimate).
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

**Writer:** 48932386371 · **Generation:** 3867 · **Legacy run:** 48932386371
**Main quote time:** 2026-12-12T04:52:40.730108+00:00 · **Legacy report time:** 2026-12-12T04:53:20.239800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD ⭐ | 5.965 | 97.96 | +2.31% | 11.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1026 | 74.10 | +0.10% | 0.23x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD ⭐ | 47633.7 | 72.26 | +0.08% | 1.64x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 737.12 | 71.94 | +0.51% | 0.77x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD ⭐ | 58.08 | 69.22 | +0.26% | 1.41x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78132 | 68.49 | +0.17% | 1.64x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD ⭐ | 7.28329 | 63.70 | +0.40% | 1.29x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | VVV/USD ⭐ | 22.333 | 63.28 | +0.11% | 1.34x | STRONG 77/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1461.7 | 60.40 | +0.14% | 0.87x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | TAO/USD | 148.1174 | 58.38 | +0.48% | 1.07x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | NEAR/USD | 2.5844 | 55.90 | +0.01% | 0.68x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | SYRUP/USD | 0.07062 | 55.78 | +0.11% | 0.38x | WEAK 43/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD ⭐ | 5.965 | 91.32 | +2.31% | 11.14x | 3011 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47668.5 | 73.58 | +0.08% | 1.64x | 157138 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 58.07 | 67.32 | +0.26% | 1.41x | 36950 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78212 | 65.48 | +0.17% | 1.64x | 25329 | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 22.394 | 63.97 | +0.11% | 1.34x | 8355 | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD | 0.04764 | 63.66 | +0.15% | 2.17x | 5064 | STRONG 77/100 | HIGH 60/100 | Watch |
| 7 | LINK/USD ⭐ | 7.28329 | 57.14 | +0.40% | 1.29x | 9090 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AVAX/USD, XBT/USD, SOL/USD, XRP/USD, LINK/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
