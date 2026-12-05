# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T02:54:54.754500+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47469785501
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e8ea6ce97f89dcef51853130766b1085ffb7c505 (atomic ledger/results publication)
**Ledger generation:** 3073 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03498 | 93.941 | 91.414 | +9.01% | +0.58% | 0.96x | 17.2 | 2026-12-05T02:54:52.908233+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04056 | 39.686 | 36.631 | +1.40% | -0.27% | 1.44x | 14.8 | 2026-12-05T02:54:52.908233+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | CT/USD | 0.125 | 37.111 | 24.490 | +0.73% | -0.16% | 2.34x | 24.0 | 2026-12-05T02:54:52.908233+00:00 | Not calibrated | WEAK 39/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 91.414 | 0.03498 | +0.58% | 0.96x |
| 2 | SKY/USD | 36.631 | 0.04056 | -0.27% | 1.44x |
| 3 | CT/USD | 24.490 | 0.125 | -0.16% | 2.34x |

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

- Persisted scans: 3073; predictions: 27875; observations: 1863701.
- Matured sampled outcomes across 1/6/24/48h: 77220; gap abstentions: 30833. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47469785501 · **Generation:** 3073 · **Legacy run:** 47469785501
**Main quote time:** 2026-12-05T02:54:54.754500+00:00 · **Legacy report time:** 2026-12-05T02:55:22.136947+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03498 | 93.94 | +0.58% | 0.96x | STRONG 72/100 | HIGH 68/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04056 | 39.69 | -0.27% | 1.44x | MODERATE 45/100 | VERY_HIGH 72/100 | Watch |
| 3 | CT/USD ⭐ | 0.125 | 37.11 | -0.16% | 2.34x | MODERATE 49/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VELO/USD | 0.00198 | 74.28 | +1.28% | 1.10x | 2566 | MODERATE 57/100 | EXTREME 96/100 | Do nothing |
| 2 | SKY/USD ⭐ | 0.04056 | 44.26 | +0.97% | 1.00x | 5361 | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | LTC/USD | 33.7 | 43.37 | +0.12% | 1.19x | 26832 | MODERATE 47/100 | HIGH 62/100 | Watch |
| 4 | CT/USD ⭐ | 0.125 | 36.53 | +0.08% | 2.19x | 2825 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SKY/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
