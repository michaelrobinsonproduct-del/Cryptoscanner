# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T03:38:41.102264+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49061772754
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5501b3fab49f7af794cfe08e401e6aedbfb55b84 (atomic ledger/results publication)
**Ledger generation:** 3966 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1473.57 | 78.539 | 62.679 | +1.10% | +0.17% | 3.10x | 0.1 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.51 | 75.131 | 66.858 | +2.06% | +0.58% | 1.54x | 3.3 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 3.9342 | 69.479 | 62.424 | +3.90% | +0.39% | 1.51x | 7.4 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48060.4 | 68.844 | 61.720 | +0.96% | +0.17% | 1.63x | 0.0 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.20156 | 66.732 | 51.581 | +1.05% | +0.03% | 21.54x | 2.5 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 723.84 | 66.393 | 63.275 | +1.38% | +0.16% | 1.23x | 2.8 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TNSR/USD | 0.01757 | 64.193 | 59.346 | +10.02% | -1.23% | 2.10x | 34.1 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0481489 | 61.499 | 45.787 | +1.24% | +0.14% | 4.13x | 0.4 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78273 | 57.543 | 59.488 | +0.71% | +0.06% | 0.77x | 1.0 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 57.74 | 57.022 | 62.103 | +1.14% | +0.16% | 0.41x | 1.7 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 39.97 | 55.400 | 54.780 | +0.33% | +0.23% | 0.95x | 5.0 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.273783 | 52.129 | 37.151 | +0.38% | -0.00% | 7.42x | 0.6 | 2026-12-13T03:38:32.927876+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.858 | 60.51 | +0.58% | 1.54x |
| 2 | ZEC/USD | 63.275 | 723.84 | +0.16% | 1.23x |
| 3 | ETH/USD | 62.679 | 1473.57 | +0.17% | 3.10x |
| 4 | UNI/USD | 62.424 | 3.9342 | +0.39% | 1.51x |
| 5 | SOL/USD | 62.103 | 57.74 | +0.16% | 0.41x |
| 6 | XBT/USD | 61.720 | 48060.4 | +0.17% | 1.63x |
| 7 | XRP/USD | 59.488 | 0.78273 | +0.06% | 0.77x |
| 8 | TNSR/USD | 59.346 | 0.01757 | -1.23% | 2.10x |
| 9 | LTC/USD | 54.780 | 39.97 | +0.23% | 0.95x |
| 10 | LINK/USD | 51.581 | 7.20156 | +0.03% | 21.54x |
| 11 | XDG/USD | 45.787 | 0.0481489 | +0.14% | 4.13x |
| 12 | TRX/USD | 37.151 | 0.273783 | -0.00% | 7.42x |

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

- Persisted scans: 3966; predictions: 37820; observations: 2399888.
- Matured sampled outcomes across 1/6/24/48h: 110414; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 892 (sampled only; not a success-rate estimate).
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

**Writer:** 49061772754 · **Generation:** 3966 · **Legacy run:** 49061772754
**Main quote time:** 2026-12-13T03:38:41.102264+00:00 · **Legacy report time:** 2026-12-13T03:39:34.635597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1473.57 | 78.54 | +0.17% | 3.10x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.51 | 75.13 | +0.58% | 1.54x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.9342 | 69.48 | +0.39% | 1.51x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48060.4 | 68.84 | +0.17% | 1.63x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.20156 | 66.73 | +0.03% | 21.54x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD ⭐ | 723.84 | 66.39 | +0.16% | 1.23x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 7 | TNSR/USD | 0.01757 | 64.19 | -1.23% | 2.10x | MODERATE 52/100 | EXTREME 89/100 | Do nothing |
| 8 | XDG/USD | 0.0481489 | 61.50 | +0.14% | 4.13x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.78273 | 57.54 | +0.06% | 0.77x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 57.74 | 57.02 | +0.16% | 0.41x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 39.97 | 55.40 | +0.23% | 0.95x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.273783 | 52.13 | -0.00% | 7.42x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9342 | 79.56 | +0.39% | 1.51x | 6229 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | MOG/USD | 4.954e-08 | 74.45 | +0.24% | 1.78x | 2525 | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD ⭐ | 1472.91 | 73.06 | +0.17% | 3.10x | 25449 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 60.45 | 72.08 | +0.58% | 1.54x | 6583 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 723.84 | 67.75 | +0.16% | 1.23x | 12586 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 48039.6 | 66.00 | +0.17% | 1.63x | 109064 | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | RIVER/USD | 1.1192 | 65.48 | +2.91% | 1.28x | 3607 | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ETH/USD, HYPE/USD, UNI/USD, XBT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
