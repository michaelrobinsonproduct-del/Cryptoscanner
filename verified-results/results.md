# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T14:41:35.521699+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51961949495
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2a670fd4254554e59b6e3d88ef57317c5365fd22 (atomic ledger/results publication)
**Ledger generation:** 5482 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00914 | 63.953 | 64.004 | +6.28% | -0.11% | 1.05x | 21.9 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | WEAK 32/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | TAO/USD | 177.4997 | 56.682 | 65.225 | +2.17% | -0.35% | 0.32x | 9.9 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.09057 | 53.029 | 47.823 | +2.10% | +0.61% | 1.22x | 10.0 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CAP/USD | 0.108175 | 52.933 | 59.228 | +3.24% | +0.13% | 0.30x | 5.6 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | AI/USD | 0.01211 | 52.878 | 38.133 | +1.59% | +0.00% | 2.47x | 8.3 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 6 | VVV/USD | 33.123 | 38.959 | 45.627 | +2.09% | +0.00% | 0.33x | 7.5 | 2026-12-26T14:41:32.420304+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 65.225 | 177.4997 | -0.35% | 0.32x |
| 2 | FUN/USD | 64.004 | 0.00914 | -0.11% | 1.05x |
| 3 | CAP/USD | 59.228 | 0.108175 | +0.13% | 0.30x |
| 4 | CC/USD | 47.823 | 0.09057 | +0.61% | 1.22x |
| 5 | VVV/USD | 45.627 | 33.123 | +0.00% | 0.33x |
| 6 | AI/USD | 38.133 | 0.01211 | +0.00% | 2.47x |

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

- Persisted scans: 5482; predictions: 53092; observations: 3310454.
- Matured sampled outcomes across 1/6/24/48h: 159940; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51961949495 · **Generation:** 5482 · **Legacy run:** 51961949495
**Main quote time:** 2026-12-26T14:41:35.521699+00:00 · **Legacy report time:** 2026-12-26T14:42:05.937305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00914 | 63.95 | -0.11% | 1.05x | WEAK 32/100 | EXTREME 92/100 | Do nothing |
| 2 | TAO/USD | 177.4997 | 56.68 | -0.35% | 0.32x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.09057 | 53.03 | +0.61% | 1.22x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | CAP/USD | 0.108175 | 52.93 | +0.13% | 0.30x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | AI/USD | 0.01211 | 52.88 | +0.00% | 2.47x | STRONG 71/100 | HIGH 67/100 | Watch |
| 6 | VVV/USD | 33.123 | 38.96 | +0.00% | 0.33x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09057 | 60.87 | +0.61% | 1.22x | 10115 | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | BLESS/USD | 0.01044 | 58.02 | +0.77% | 1.82x | 483 | MODERATE 59/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
