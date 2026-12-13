# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T19:30:45.769554+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49152998188
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 61c47070653c8ba91ca668cc4547958973f0c445 (atomic ledger/results publication)
**Ledger generation:** 4034 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5153 | 81.642 | 65.127 | +1.70% | +0.30% | 8.58x | 3.6 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.34 | 71.055 | 78.363 | +3.46% | +0.10% | 0.22x | 1.6 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 727.05 | 65.802 | 66.635 | +1.83% | +0.06% | 0.89x | 2.3 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 47942.6 | 65.066 | 59.988 | +0.71% | +0.02% | 1.50x | 0.0 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5514 | 63.606 | 48.152 | +2.47% | +0.09% | 5.36x | 1.8 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9719 | 62.708 | 72.256 | +4.90% | +0.07% | 0.01x | 5.8 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78902 | 62.665 | 65.284 | +1.52% | -0.03% | 0.75x | 0.8 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 57.81 | 61.227 | 62.098 | +1.26% | -0.03% | 0.93x | 3.5 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1475.37 | 60.243 | 63.544 | +1.23% | +0.04% | 0.65x | 0.1 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.124064 | 51.095 | 48.606 | +0.94% | +0.11% | 1.19x | 1.5 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276442 | 46.275 | 43.972 | +1.36% | +0.07% | 1.19x | 1.3 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0480477 | 43.115 | 45.411 | +1.03% | +0.02% | 0.76x | 0.9 | 2026-12-13T19:30:39.403924+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.363 | 61.34 | +0.10% | 0.22x |
| 2 | UNI/USD | 72.256 | 3.9719 | +0.07% | 0.01x |
| 3 | ZEC/USD | 66.635 | 727.05 | +0.06% | 0.89x |
| 4 | XRP/USD | 65.284 | 0.78902 | -0.03% | 0.75x |
| 5 | NEAR/USD | 65.127 | 2.5153 | +0.30% | 8.58x |
| 6 | ETH/USD | 63.544 | 1475.37 | +0.04% | 0.65x |
| 7 | SOL/USD | 62.098 | 57.81 | -0.03% | 0.93x |
| 8 | XBT/USD | 59.988 | 47942.6 | +0.02% | 1.50x |
| 9 | XLM/USD | 48.606 | 0.124064 | +0.11% | 1.19x |
| 10 | DOT/USD | 48.152 | 0.5514 | +0.09% | 5.36x |
| 11 | XDG/USD | 45.411 | 0.0480477 | +0.02% | 0.76x |
| 12 | TRX/USD | 43.972 | 0.276442 | +0.07% | 1.19x |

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

- Persisted scans: 4034; predictions: 38636; observations: 2440824.
- Matured sampled outcomes across 1/6/24/48h: 113731; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49152998188 · **Generation:** 4034 · **Legacy run:** 49152998188
**Main quote time:** 2026-12-13T19:30:45.769554+00:00 · **Legacy report time:** 2026-12-13T19:31:27.350891+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5153 | 81.64 | +0.30% | 8.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 61.34 | 71.06 | +0.10% | 0.22x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 727.05 | 65.80 | +0.06% | 0.89x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 47942.6 | 65.07 | +0.02% | 1.50x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | DOT/USD | 0.5514 | 63.61 | +0.09% | 5.36x | STRONG 77/100 | HIGH 60/100 | Watch |
| 6 | UNI/USD | 3.9719 | 62.71 | +0.07% | 0.01x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.78902 | 62.67 | -0.03% | 0.75x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 57.81 | 61.23 | -0.03% | 0.93x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1475.37 | 60.24 | +0.04% | 0.65x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.124064 | 51.10 | +0.11% | 1.19x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.276442 | 46.27 | +0.07% | 1.19x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | XDG/USD | 0.0480477 | 43.12 | +0.02% | 0.76x | WEAK 42/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5154 | 73.43 | +0.30% | 8.58x | 9289 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
