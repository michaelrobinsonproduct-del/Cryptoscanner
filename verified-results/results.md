# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T10:25:16.655355+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48762547969
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7f35839159406749dd8dfa0a695cb2a874919a70 (atomic ledger/results publication)
**Ledger generation:** 3783 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.000577 | 81.132 | 59.440 | +8.35% | +1.34% | 4.27x | 34.5 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | LTC/USD | 36.58 | 78.203 | 64.318 | +1.53% | -0.05% | 2.42x | 2.7 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.11971 | 77.725 | 66.554 | +2.06% | -0.61% | 2.42x | 4.7 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103511 | 72.870 | 58.826 | +3.19% | -0.19% | 5.08x | 6.1 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0473898 | 71.290 | 56.935 | +1.05% | -0.13% | 23.24x | 1.7 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1134 | 69.505 | 68.006 | +7.39% | -0.44% | 1.37x | 17.7 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ETH/USD | 1456.29 | 64.531 | 58.857 | +0.56% | -0.04% | 1.59x | 0.1 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | GBP/USD | 1.2957 | 64.093 | 57.594 | +0.41% | -0.09% | 1.70x | 0.5 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09775 | 61.538 | 57.483 | +1.23% | +1.25% | 0.78x | 12.3 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5744 | 57.262 | 58.361 | +0.74% | +0.00% | 0.89x | 3.5 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.26959 | 56.885 | 43.149 | +0.48% | -0.06% | 2.40x | 2.4 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AUD/USD | 0.65304 | 46.068 | 40.099 | +0.62% | -0.07% | 1.63x | 2.3 | 2026-12-11T10:25:10.285360+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 68.006 | 0.1134 | -0.44% | 1.37x |
| 2 | XLM/USD | 66.554 | 0.11971 | -0.61% | 2.42x |
| 3 | LTC/USD | 64.318 | 36.58 | -0.05% | 2.42x |
| 4 | AKE/USD | 59.440 | 0.000577 | +1.34% | 4.27x |
| 5 | ETH/USD | 58.857 | 1456.29 | -0.04% | 1.59x |
| 6 | CAP/USD | 58.826 | 0.103511 | -0.19% | 5.08x |
| 7 | SUI/USD | 58.361 | 0.5744 | +0.00% | 0.89x |
| 8 | GBP/USD | 57.594 | 1.2957 | -0.09% | 1.70x |
| 9 | ALGO/USD | 57.483 | 0.09775 | +1.25% | 0.78x |
| 10 | XDG/USD | 56.935 | 0.0473898 | -0.13% | 23.24x |
| 11 | TRX/USD | 43.149 | 0.26959 | -0.06% | 2.40x |
| 12 | AUD/USD | 40.099 | 0.65304 | -0.07% | 1.63x |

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

- Persisted scans: 3783; predictions: 35647; observations: 2290011.
- Matured sampled outcomes across 1/6/24/48h: 101743; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 696 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48762547969 · **Generation:** 3783 · **Legacy run:** 48762547969
**Main quote time:** 2026-12-11T10:25:16.655355+00:00 · **Legacy report time:** 2026-12-11T10:25:57.176304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.000577 | 81.13 | +1.34% | 4.27x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | LTC/USD | 36.58 | 78.20 | -0.05% | 2.42x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.11971 | 77.73 | -0.61% | 2.42x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD | 0.103511 | 72.87 | -0.19% | 5.08x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0473898 | 71.29 | -0.13% | 23.24x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | PONS/USD | 0.1134 | 69.50 | -0.44% | 1.37x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 7 | ETH/USD | 1456.29 | 64.53 | -0.04% | 1.59x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | GBP/USD | 1.2957 | 64.09 | -0.09% | 1.70x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.09775 | 61.54 | +1.25% | 0.78x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5744 | 57.26 | +0.00% | 0.89x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.26959 | 56.88 | -0.06% | 2.40x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | AUD/USD | 0.65304 | 46.07 | -0.07% | 1.63x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.000577 | 83.04 | +1.34% | 4.27x | 3943 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | CC/USD | 0.0696 | 64.40 | +0.13% | 3.33x | 4679 | STRONG 77/100 | HIGH 60/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
