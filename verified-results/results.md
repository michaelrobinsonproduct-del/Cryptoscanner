# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T08:57:10.868764+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50764444992
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2d515d264a0d494b4015702b93975e72e3d3406 (atomic ledger/results publication)
**Ledger generation:** 4865 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.02759 | 72.549 | 63.760 | +8.54% | +0.26% | 1.75x | 29.1 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | INJ/USD | 5.048 | 56.879 | 54.236 | +3.02% | -0.10% | 1.31x | 5.9 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.0839 | 55.778 | 63.213 | +4.99% | -0.11% | 0.31x | 14.3 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | FIGHT/USD | 0.03715 | 46.155 | 30.751 | +2.62% | +0.08% | 3.87x | 40.5 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | AUD/USD | 0.64815 | 41.447 | 37.674 | +0.27% | +0.01% | 1.37x | 1.1 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8267 | 33.597 | 33.060 | +1.57% | +0.66% | 0.73x | 22.8 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | DCR/USD | 7.475 | 21.291 | 30.518 | +0.43% | -0.84% | 0.50x | 8.0 | 2026-12-21T08:57:05.779738+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 63.760 | 0.02759 | +0.26% | 1.75x |
| 2 | TRUST/USD | 63.213 | 0.0839 | -0.11% | 0.31x |
| 3 | INJ/USD | 54.236 | 5.048 | -0.10% | 1.31x |
| 4 | AUD/USD | 37.674 | 0.64815 | +0.01% | 1.37x |
| 5 | PIEVERSE/USD | 33.060 | 3.8267 | +0.66% | 0.73x |
| 6 | FIGHT/USD | 30.751 | 0.03715 | +0.08% | 3.87x |
| 7 | DCR/USD | 30.518 | 7.475 | -0.84% | 0.50x |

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

- Persisted scans: 4865; predictions: 47699; observations: 2939580.
- Matured sampled outcomes across 1/6/24/48h: 140759; gap abstentions: 47050. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50764444992 · **Generation:** 4865 · **Legacy run:** 50764444992
**Main quote time:** 2026-12-21T08:57:10.868764+00:00 · **Legacy report time:** 2026-12-21T08:57:47.316149+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02759 | 72.55 | +0.26% | 1.75x | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 2 | INJ/USD | 5.048 | 56.88 | -0.10% | 1.31x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 3 | TRUST/USD | 0.0839 | 55.78 | -0.11% | 0.31x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 4 | FIGHT/USD ⭐ | 0.03715 | 46.15 | +0.08% | 3.87x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 5 | AUD/USD | 0.64815 | 41.45 | +0.01% | 1.37x | MODERATE 56/100 | HIGH 60/100 | Watch |
| 6 | PIEVERSE/USD | 3.8267 | 33.60 | +0.66% | 0.73x | WEAK 37/100 | EXTREME 87/100 | Do nothing |
| 7 | DCR/USD | 7.475 | 21.29 | -0.84% | 0.50x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.03715 | 55.36 | +0.08% | 3.87x | 1685 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
