# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T00:25:33.467113+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48904884636
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 744d01349035b9951a944304a969f1d636db68a5 (atomic ledger/results publication)
**Ledger generation:** 3847 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47238.5 | 75.037 | 59.550 | +0.65% | +0.10% | 3.69x | 0.0 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.77726 | 73.910 | 57.802 | +0.41% | +0.22% | 6.52x | 0.1 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 720.7 | 72.469 | 57.074 | +0.52% | +0.08% | 5.66x | 3.2 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.01 | 71.174 | 56.507 | +0.33% | -0.07% | 5.77x | 1.7 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.54 | 69.555 | 57.186 | +0.44% | +0.17% | 2.15x | 1.7 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0474539 | 62.324 | 51.182 | +0.37% | +0.05% | 2.09x | 0.1 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.125452 | 60.120 | 44.630 | +0.28% | +0.10% | 3.06x | 6.8 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.617e-06 | 56.977 | 41.424 | +0.50% | +0.11% | 2.91x | 2.8 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BNB/USD | 447.26 | 52.901 | 37.520 | +0.39% | +0.08% | 2.65x | 3.1 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.696 | 50.105 | 36.505 | +0.28% | -0.28% | 7.06x | 1.8 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XMR/USD | 341.34 | 49.163 | 54.387 | +0.96% | +0.09% | 0.43x | 14.6 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02541 | 43.720 | 31.886 | +0.63% | +0.83% | 1.77x | 11.8 | 2026-12-12T00:25:27.312305+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 59.550 | 47238.5 | +0.10% | 3.69x |
| 2 | XRP/USD | 57.802 | 0.77726 | +0.22% | 6.52x |
| 3 | SOL/USD | 57.186 | 57.54 | +0.17% | 2.15x |
| 4 | ZEC/USD | 57.074 | 720.7 | +0.08% | 5.66x |
| 5 | HYPE/USD | 56.507 | 60.01 | -0.07% | 5.77x |
| 6 | XMR/USD | 54.387 | 341.34 | +0.09% | 0.43x |
| 7 | XDG/USD | 51.182 | 0.0474539 | +0.05% | 2.09x |
| 8 | ADA/USD | 44.630 | 0.125452 | +0.10% | 3.06x |
| 9 | PEPE/USD | 41.424 | 3.617e-06 | +0.11% | 2.91x |
| 10 | BNB/USD | 37.520 | 447.26 | +0.08% | 2.65x |
| 11 | AVAX/USD | 36.505 | 5.696 | -0.28% | 7.06x |
| 12 | XPL/USD | 31.886 | 0.02541 | +0.83% | 1.77x |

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

- Persisted scans: 3847; predictions: 36415; observations: 2328332.
- Matured sampled outcomes across 1/6/24/48h: 104843; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 761 (sampled only; not a success-rate estimate).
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

**Writer:** 48904884636 · **Generation:** 3847 · **Legacy run:** 48904884636
**Main quote time:** 2026-12-12T00:25:33.467113+00:00 · **Legacy report time:** 2026-12-12T00:26:16.749022+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47238.5 | 75.04 | +0.10% | 3.69x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.77726 | 73.91 | +0.22% | 6.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 720.7 | 72.47 | +0.08% | 5.66x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 60.01 | 71.17 | -0.07% | 5.77x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD ⭐ | 57.54 | 69.56 | +0.17% | 2.15x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0474539 | 62.32 | +0.05% | 2.09x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.125452 | 60.12 | +0.10% | 3.06x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.617e-06 | 56.98 | +0.11% | 2.91x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD ⭐ | 447.26 | 52.90 | +0.08% | 2.65x | STRONG 81/100 | HIGH 60/100 | Watch |
| 10 | AVAX/USD | 5.696 | 50.10 | -0.28% | 7.06x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | XMR/USD | 341.34 | 49.16 | +0.09% | 0.43x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | XPL/USD | 0.02541 | 43.72 | +0.83% | 1.77x | MODERATE 62/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47220.3 | 67.60 | +0.10% | 3.69x | 159956 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.77724 | 65.29 | +0.22% | 6.52x | 26426 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD | 0.5787 | 59.69 | +0.10% | 10.78x | 4924 | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 57.54 | 58.88 | +0.17% | 2.15x | 37371 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | XLM/USD | 0.12352 | 53.85 | +0.15% | 3.15x | 11043 | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD ⭐ | 719.24 | 52.68 | +0.08% | 5.66x | 27858 | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD ⭐ | 0.125452 | 50.97 | +0.10% | 3.06x | 5847 | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.614e-06 | 50.02 | +0.11% | 2.91x | 3570 | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD ⭐ | 447.11 | 48.36 | +0.08% | 2.65x | 3489 | STRONG 79/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XBT/USD, XRP/USD, ZEC/USD, SOL/USD, ADA/USD, PEPE/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
