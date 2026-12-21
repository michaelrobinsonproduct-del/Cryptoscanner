# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:58:17.659710+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50885560768
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7633b85c5c14f96cc68394ee6c89f937ee0ecfbf (atomic ledger/results publication)
**Ledger generation:** 4919 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00857 | 56.425 | 70.052 | +6.86% | -1.16% | 0.22x | 11.7 | 2026-12-21T19:58:13.811302+00:00 | Not calibrated | WEAK 28/100 | EXTREME 98/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04632 | 52.505 | 57.878 | +3.90% | +0.09% | 0.42x | 4.3 | 2026-12-21T19:58:13.811302+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64902 | 47.970 | 42.775 | +0.41% | +0.02% | 1.51x | 1.5 | 2026-12-21T19:58:13.811302+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.0773 | 34.195 | 38.942 | +1.56% | -0.01% | 0.53x | 9.1 | 2026-12-21T19:58:13.811302+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.479 | 22.645 | 31.570 | +0.48% | +0.01% | 0.10x | 6.7 | 2026-12-21T19:58:13.811302+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.052 | 0.00857 | -1.16% | 0.22x |
| 2 | SKY/USD | 57.878 | 0.04632 | +0.09% | 0.42x |
| 3 | AUD/USD | 42.775 | 0.64902 | +0.02% | 1.51x |
| 4 | CC/USD | 38.942 | 0.0773 | -0.01% | 0.53x |
| 5 | DCR/USD | 31.570 | 7.479 | +0.01% | 0.10x |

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

- Persisted scans: 4919; predictions: 48033; observations: 2972195.
- Matured sampled outcomes across 1/6/24/48h: 141373; gap abstentions: 48074. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50885560768 · **Generation:** 4919 · **Legacy run:** 50885560768
**Main quote time:** 2026-12-21T19:58:17.659710+00:00 · **Legacy report time:** 2026-12-21T19:58:50.870577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00857 | 56.43 | -1.16% | 0.22x | WEAK 28/100 | EXTREME 98/100 | Do nothing |
| 2 | SKY/USD | 0.04632 | 52.51 | +0.09% | 0.42x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 3 | AUD/USD | 0.64902 | 47.97 | +0.02% | 1.51x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.0773 | 34.19 | -0.01% | 0.53x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | DCR/USD | 7.479 | 22.65 | +0.01% | 0.10x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |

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
