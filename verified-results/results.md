# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:32:43.612437+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50780672816
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f62b6a337d5e9c4159ddf139a2c040176fd639f (atomic ledger/results publication)
**Ledger generation:** 4873 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08616 | 86.519 | 67.915 | +7.82% | +0.72% | 3.12x | 23.3 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.9189 | 77.924 | 58.127 | +4.01% | +0.96% | 2.91x | 6.9 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | STRONG 94/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | DRIFT/USD | 0.006366 | 72.683 | 60.296 | +7.88% | +3.44% | 0.52x | 31.5 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04571 | 52.069 | 47.989 | +2.53% | -0.13% | 1.47x | 2.2 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | INJ/USD | 4.97 | 44.656 | 42.846 | +1.43% | +0.44% | 0.96x | 6.0 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | AUD/USD | 0.64821 | 37.556 | 38.615 | +0.28% | +0.00% | 0.89x | 0.9 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | WEAK 39/100 | HIGH 62/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00039739 | 7.655 | 16.782 | +0.36% | -0.41% | 0.29x | 35.3 | 2026-12-21T10:32:41.138927+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.915 | 0.08616 | +0.72% | 3.12x |
| 2 | DRIFT/USD | 60.296 | 0.006366 | +3.44% | 0.52x |
| 3 | PIEVERSE/USD | 58.127 | 3.9189 | +0.96% | 2.91x |
| 4 | SKY/USD | 47.989 | 0.04571 | -0.13% | 1.47x |
| 5 | INJ/USD | 42.846 | 4.97 | +0.44% | 0.96x |
| 6 | AUD/USD | 38.615 | 0.64821 | +0.00% | 0.89x |
| 7 | AKE/USD | 16.782 | 0.00039739 | -0.41% | 0.29x |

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

- Persisted scans: 4873; predictions: 47753; observations: 2944412.
- Matured sampled outcomes across 1/6/24/48h: 140834; gap abstentions: 47206. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50780672816 · **Generation:** 4873 · **Legacy run:** 50780672816
**Main quote time:** 2026-12-21T10:32:43.612437+00:00 · **Legacy report time:** 2026-12-21T10:33:26.513729+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08616 | 86.52 | +0.72% | 3.12x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.9189 | 77.92 | +0.96% | 2.91x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | DRIFT/USD | 0.006366 | 72.68 | +3.44% | 0.52x | MODERATE 56/100 | EXTREME 100/100 | Do nothing |
| 4 | SKY/USD | 0.04571 | 52.07 | -0.13% | 1.47x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 5 | INJ/USD | 4.97 | 44.66 | +0.44% | 0.96x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | AUD/USD | 0.64821 | 37.56 | +0.00% | 0.89x | WEAK 39/100 | HIGH 62/100 | Watch |
| 7 | AKE/USD | 0.00039739 | 7.65 | -0.41% | 0.29x | WEAK 0/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08605 | 82.82 | +0.72% | 3.12x | 3265 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.9189 | 82.62 | +0.96% | 2.91x | 2944 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUST/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
