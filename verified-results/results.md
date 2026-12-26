# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T16:56:53.528439+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51977943073
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6597a144f0935bdd602ed99ee82ceb940802328b (atomic ledger/results publication)
**Ledger generation:** 5492 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.5193 | 85.230 | 69.913 | +2.76% | +0.06% | 15.04x | 8.8 | 2026-12-26T16:56:48.021673+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00922 | 74.084 | 65.190 | +7.21% | +0.33% | 1.73x | 21.7 | 2026-12-26T16:56:48.021673+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | CAP/USD | 0.107991 | 66.039 | 51.686 | +3.07% | -0.13% | 5.48x | 18.8 | 2026-12-26T16:56:48.021673+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | CC/USD | 0.0899 | 44.284 | 45.249 | +1.34% | +0.57% | 0.62x | 3.3 | 2026-12-26T16:56:48.021673+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.02247 | 22.797 | 29.859 | +1.31% | -0.13% | 0.36x | 22.3 | 2026-12-26T16:56:48.021673+00:00 | Not calibrated | WEAK 6/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 69.913 | 178.5193 | +0.06% | 15.04x |
| 2 | FUN/USD | 65.190 | 0.00922 | +0.33% | 1.73x |
| 3 | CAP/USD | 51.686 | 0.107991 | -0.13% | 5.48x |
| 4 | CC/USD | 45.249 | 0.0899 | +0.57% | 0.62x |
| 5 | FIGHT/USD | 29.859 | 0.02247 | -0.13% | 0.36x |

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

- Persisted scans: 5492; predictions: 53168; observations: 3316484.
- Matured sampled outcomes across 1/6/24/48h: 160301; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51977943073 · **Generation:** 5492 · **Legacy run:** 51977943073
**Main quote time:** 2026-12-26T16:56:53.528439+00:00 · **Legacy report time:** 2026-12-26T16:57:27.473138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.5193 | 85.23 | +0.06% | 15.04x | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00922 | 74.08 | +0.33% | 1.73x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 3 | CAP/USD | 0.107991 | 66.04 | -0.13% | 5.48x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | CC/USD | 0.0899 | 44.28 | +0.57% | 0.62x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 5 | FIGHT/USD | 0.02247 | 22.80 | -0.13% | 0.36x | WEAK 6/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.5193 | 83.71 | +0.06% | 15.04x | 11478 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00922 | 69.72 | +0.33% | 1.73x | 2066 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 3 | HYPE/USD | 70.02 | 51.69 | +0.06% | 1.25x | 7943 | MODERATE 51/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
