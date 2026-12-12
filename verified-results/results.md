# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T05:35:45.733792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48936471074
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88086cf77f7cd3332feb4a151c060f2de0bf7034 (atomic ledger/results publication)
**Ledger generation:** 3870 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1011 | 82.639 | 71.505 | +4.98% | -0.39% | 2.31x | 19.7 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5862 | 78.869 | 64.210 | +1.56% | -0.07% | 4.22x | 3.4 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07174 | 76.189 | 60.351 | +6.88% | +0.17% | 5.46x | 32.1 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ARB/USD | 0.1024 | 73.010 | 65.229 | +5.13% | -1.44% | 25.10x | 19.6 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | XDG/USD | 0.047831 | 70.850 | 55.892 | +1.17% | -0.01% | 2.84x | 0.9 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 743.48 | 70.615 | 76.669 | +3.70% | +0.52% | 0.13x | 8.5 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.675e-06 | 68.870 | 51.684 | +2.11% | +0.44% | 2.83x | 2.7 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 58.04 | 65.664 | 63.302 | +1.31% | +0.28% | 1.10x | 1.7 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.28401 | 64.157 | 59.429 | +0.78% | +0.15% | 1.40x | 2.0 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 59.98 | 63.050 | 56.156 | +0.28% | +0.12% | 1.63x | 1.7 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.904 | 59.550 | 64.143 | +3.94% | +0.20% | 0.44x | 5.1 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78247 | 57.133 | 62.514 | +1.08% | +0.16% | 0.38x | 0.1 | 2026-12-12T05:35:39.242149+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.669 | 743.48 | +0.52% | 0.13x |
| 2 | ENA/USD | 71.505 | 0.1011 | -0.39% | 2.31x |
| 3 | ARB/USD | 65.229 | 0.1024 | -1.44% | 25.10x |
| 4 | SUI/USD | 64.210 | 0.5862 | -0.07% | 4.22x |
| 5 | AVAX/USD | 64.143 | 5.904 | +0.20% | 0.44x |
| 6 | SOL/USD | 63.302 | 58.04 | +0.28% | 1.10x |
| 7 | XRP/USD | 62.514 | 0.78247 | +0.16% | 0.38x |
| 8 | SYRUP/USD | 60.351 | 0.07174 | +0.17% | 5.46x |
| 9 | LINK/USD | 59.429 | 7.28401 | +0.15% | 1.40x |
| 10 | HYPE/USD | 56.156 | 59.98 | +0.12% | 1.63x |
| 11 | XDG/USD | 55.892 | 0.047831 | -0.01% | 2.84x |
| 12 | PEPE/USD | 51.684 | 3.675e-06 | +0.44% | 2.83x |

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

- Persisted scans: 3870; predictions: 36677; observations: 2342155.
- Matured sampled outcomes across 1/6/24/48h: 105852; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 774 (sampled only; not a success-rate estimate).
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

**Writer:** 48936471074 · **Generation:** 3870 · **Legacy run:** 48936471074
**Main quote time:** 2026-12-12T05:35:45.733792+00:00 · **Legacy report time:** 2026-12-12T05:36:36.195268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1011 | 82.64 | -0.39% | 2.31x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 2 | SUI/USD | 0.5862 | 78.87 | -0.07% | 4.22x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | SYRUP/USD ⭐ | 0.07174 | 76.19 | +0.17% | 5.46x | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 4 | ARB/USD | 0.1024 | 73.01 | -1.44% | 25.10x | MODERATE 62/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | XDG/USD | 0.047831 | 70.85 | -0.01% | 2.84x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 743.48 | 70.61 | +0.52% | 0.13x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.675e-06 | 68.87 | +0.44% | 2.83x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 58.04 | 65.66 | +0.28% | 1.10x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.28401 | 64.16 | +0.15% | 1.40x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 59.98 | 63.05 | +0.12% | 1.63x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 11 | AVAX/USD | 5.904 | 59.55 | +0.20% | 0.44x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.78247 | 57.13 | +0.16% | 0.38x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07174 | 77.57 | +0.17% | 5.46x | 2427 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.683e-06 | 67.73 | +0.44% | 2.83x | 3443 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.08 | 62.88 | +0.28% | 1.10x | 36597 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SYRUP/USD, PEPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
