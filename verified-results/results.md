# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T15:22:20.960051+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46677719621
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7b54d5cf8ec748029d44020d5bd30f4338d85acb (atomic ledger/results publication)
**Ledger generation:** 2603 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.0539 | 91.232 | 79.944 | +8.17% | -0.35% | 2.30x | 1.9 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 2 | VVV/USD | 25.019 | 66.102 | 68.091 | +2.64% | -1.82% | 1.71x | 10.8 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | XBT/USD | 60704.4 | 63.601 | 67.766 | +1.96% | -0.42% | 0.79x | 1.9 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1690.93 | 63.345 | 65.338 | +1.65% | -0.56% | 1.08x | 2.4 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.0933 | 63.142 | 70.802 | +11.76% | -0.13% | 0.30x | 29.1 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002898 | 62.847 | 73.534 | +3.39% | -0.55% | 0.21x | 10.4 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | WLFI/USD | 0.01462 | 61.914 | 70.098 | +11.77% | -0.96% | 0.66x | 20.6 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 26/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.08031 | 58.153 | 46.005 | +1.39% | -0.57% | 9.73x | 3.7 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 68.96 | 55.553 | 64.471 | +1.46% | -1.06% | 0.64x | 1.5 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | SOL/USD | 72.86 | 54.731 | 57.886 | +0.51% | -0.59% | 0.98x | 1.4 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.66301 | 53.307 | 40.757 | +0.28% | -0.09% | 2.30x | 1.2 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1071 | 52.982 | 62.873 | +3.18% | -1.02% | 0.52x | 18.7 | 2026-12-01T15:22:12.960307+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 79.944 | 0.0539 | -0.35% | 2.30x |
| 2 | PUMP/USD | 73.534 | 0.002898 | -0.55% | 0.21x |
| 3 | USELESS/USD | 70.802 | 0.0933 | -0.13% | 0.30x |
| 4 | WLFI/USD | 70.098 | 0.01462 | -0.96% | 0.66x |
| 5 | VVV/USD | 68.091 | 25.019 | -1.82% | 1.71x |
| 6 | XBT/USD | 67.766 | 60704.4 | -0.42% | 0.79x |
| 7 | ETH/USD | 65.338 | 1690.93 | -0.56% | 1.08x |
| 8 | HYPE/USD | 64.471 | 68.96 | -1.06% | 0.64x |
| 9 | ENA/USD | 62.873 | 0.1071 | -1.02% | 0.52x |
| 10 | SOL/USD | 57.886 | 72.86 | -0.59% | 0.98x |
| 11 | ALGO/USD | 46.005 | 0.08031 | -0.57% | 9.73x |
| 12 | AUD/USD | 40.757 | 0.66301 | -0.09% | 2.30x |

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

- Persisted scans: 2603; predictions: 23432; observations: 1577774.
- Matured sampled outcomes across 1/6/24/48h: 62256; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46677719621 · **Generation:** 2603 · **Legacy run:** 46677719621
**Main quote time:** 2026-12-01T15:22:20.960051+00:00 · **Legacy report time:** 2026-12-01T15:23:06.844004+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.0539 | 91.23 | -0.35% | 2.30x | STRONG 76/100 | HIGH 66/100 | Watch |
| 2 | VVV/USD | 25.019 | 66.10 | -1.82% | 1.71x | MODERATE 48/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | XBT/USD | 60704.4 | 63.60 | -0.42% | 0.79x | WEAK 37/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1690.93 | 63.35 | -0.56% | 1.08x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | USELESS/USD | 0.0933 | 63.14 | -0.13% | 0.30x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 6 | PUMP/USD | 0.002898 | 62.85 | -0.55% | 0.21x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | WLFI/USD | 0.01462 | 61.91 | -0.96% | 0.66x | WEAK 26/100 | EXTREME 93/100 | Do nothing |
| 8 | ALGO/USD | 0.08031 | 58.15 | -0.57% | 9.73x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 68.96 | 55.55 | -1.06% | 0.64x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | SOL/USD | 72.86 | 54.73 | -0.59% | 0.98x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | AUD/USD | 0.66301 | 53.31 | -0.09% | 2.30x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.1071 | 52.98 | -1.02% | 0.52x | WEAK 26/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.00625 | 80.35 | +2.54% | 1.43x | 4632 | STRONG 85/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
