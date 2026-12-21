# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T22:49:30.550600+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50917550302
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c52abe0c1cb2563fd776205719758fd77ff643a3 (atomic ledger/results publication)
**Ledger generation:** 4935 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00859 | 76.700 | 70.169 | +7.11% | +0.00% | 1.65x | 11.6 | 2026-12-21T22:49:25.782133+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CAP/USD | 0.09354 | 58.971 | 44.632 | +1.96% | +0.55% | 2.16x | 0.1 | 2026-12-21T22:49:25.782133+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 3 | CC/USD | 0.07841 | 55.128 | 51.850 | +3.02% | -0.17% | 1.41x | 6.4 | 2026-12-21T22:49:25.782133+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64889 | 35.944 | 43.342 | +0.39% | +0.03% | 0.25x | 2.0 | 2026-12-21T22:49:25.782133+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DBR/USD | 0.01453 | 25.204 | 32.116 | +2.18% | -0.21% | 0.41x | 27.6 | 2026-12-21T22:49:25.782133+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.169 | 0.00859 | +0.00% | 1.65x |
| 2 | CC/USD | 51.850 | 0.07841 | -0.17% | 1.41x |
| 3 | CAP/USD | 44.632 | 0.09354 | +0.55% | 2.16x |
| 4 | AUD/USD | 43.342 | 0.64889 | +0.03% | 0.25x |
| 5 | DBR/USD | 32.116 | 0.01453 | -0.21% | 0.41x |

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

- Persisted scans: 4935; predictions: 48108; observations: 2981856.
- Matured sampled outcomes across 1/6/24/48h: 141540; gap abstentions: 48358. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50917550302 · **Generation:** 4935 · **Legacy run:** 50917550302
**Main quote time:** 2026-12-21T22:49:30.550600+00:00 · **Legacy report time:** 2026-12-21T22:50:17.716948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00859 | 76.70 | +0.00% | 1.65x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD ⭐ | 0.09354 | 58.97 | +0.55% | 2.16x | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD | 0.07841 | 55.13 | -0.17% | 1.41x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 4 | AUD/USD | 0.64889 | 35.94 | +0.03% | 0.25x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 5 | DBR/USD | 0.01453 | 25.20 | -0.21% | 0.41x | WEAK 8/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.09354 | 68.80 | +0.34% | 3.00x | 2507 | STRONG 99/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
