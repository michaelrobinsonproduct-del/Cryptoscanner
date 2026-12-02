# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:13:11.779699+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46888512792
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** abad6927115824b6d0210155ee7f4a39c9b74705 (atomic ledger/results publication)
**Ledger generation:** 2732 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1679.12 | 76.635 | 62.330 | +1.05% | -0.14% | 2.93x | 0.1 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 59797.7 | 70.101 | 56.886 | +0.27% | -0.23% | 2.43x | 0.0 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0590485 | 68.767 | 55.337 | +0.63% | -0.11% | 2.40x | 0.2 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 149.83 | 64.035 | 66.915 | +4.48% | -0.25% | 0.84x | 6.7 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | RARE/USD | 0.01111 | 62.643 | 63.118 | +7.03% | -0.18% | 1.04x | 27.0 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 31/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.026689 | 60.007 | 56.522 | +4.07% | -0.78% | 1.74x | 6.4 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | EVAA/USD | 14.7909 | 56.564 | 81.656 | +6.75% | -3.89% | 0.44x | 13.2 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 28/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6714 | 53.586 | 55.415 | +0.61% | -0.24% | 0.94x | 3.0 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SPACE/USD | 0.006323 | 52.704 | 54.084 | +3.35% | +0.97% | 0.38x | 1.6 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | LINK/USD | 8.95744 | 50.708 | 55.399 | +0.58% | -0.21% | 0.64x | 3.6 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07747 | 50.163 | 54.264 | +3.28% | -0.42% | 0.80x | 7.7 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.293066 | 43.857 | 50.282 | +1.66% | -0.04% | 0.38x | 0.1 | 2026-12-02T13:13:05.591290+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | EVAA/USD | 81.656 | 14.7909 | -3.89% | 0.44x |
| 2 | QNT/USD | 66.915 | 149.83 | -0.25% | 0.84x |
| 3 | RARE/USD | 63.118 | 0.01111 | -0.18% | 1.04x |
| 4 | ETH/USD | 62.330 | 1679.12 | -0.14% | 2.93x |
| 5 | XBT/USD | 56.886 | 59797.7 | -0.23% | 2.43x |
| 6 | SENT/USD | 56.522 | 0.026689 | -0.78% | 1.74x |
| 7 | SUI/USD | 55.415 | 0.6714 | -0.24% | 0.94x |
| 8 | LINK/USD | 55.399 | 8.95744 | -0.21% | 0.64x |
| 9 | XDG/USD | 55.337 | 0.0590485 | -0.11% | 2.40x |
| 10 | CC/USD | 54.264 | 0.07747 | -0.42% | 0.80x |
| 11 | SPACE/USD | 54.084 | 0.006323 | +0.97% | 0.38x |
| 12 | TRX/USD | 50.282 | 0.293066 | -0.04% | 0.38x |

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

- Persisted scans: 2732; predictions: 24850; observations: 1656588.
- Matured sampled outcomes across 1/6/24/48h: 68043; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 313 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46888512792 · **Generation:** 2732 · **Legacy run:** 46888512792
**Main quote time:** 2026-12-02T13:13:11.779699+00:00 · **Legacy report time:** 2026-12-02T13:14:05.095721+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1679.12 | 76.63 | -0.14% | 2.93x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 59797.7 | 70.10 | -0.23% | 2.43x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0590485 | 68.77 | -0.11% | 2.40x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD | 149.83 | 64.04 | -0.25% | 0.84x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | RARE/USD | 0.01111 | 62.64 | -0.18% | 1.04x | WEAK 31/100 | EXTREME 92/100 | Do nothing |
| 6 | SENT/USD | 0.026689 | 60.01 | -0.78% | 1.74x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 7 | EVAA/USD | 14.7909 | 56.56 | -3.89% | 0.44x | WEAK 28/100 | EXTREME 86/100 | Do nothing |
| 8 | SUI/USD | 0.6714 | 53.59 | -0.24% | 0.94x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | SPACE/USD | 0.006323 | 52.70 | +0.97% | 0.38x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 10 | LINK/USD | 8.95744 | 50.71 | -0.21% | 0.64x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | CC/USD | 0.07747 | 50.16 | -0.42% | 0.80x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | TRX/USD | 0.293066 | 43.86 | -0.04% | 0.38x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
