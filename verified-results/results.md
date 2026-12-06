# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T14:16:54.655611+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47659667279
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9a4a7ca7759c10547a8914272fbf943c0cbe2c0a (atomic ledger/results publication)
**Ledger generation:** 3255 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.409 | 115.942 | 98.152 | +10.86% | +0.56% | 9.88x | 3.7 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1423.4 | 107.101 | 99.122 | +7.19% | +0.77% | 1.41x | 1.8 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 60.74 | 103.455 | 99.177 | +7.41% | +0.49% | 1.18x | 1.6 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 45963.5 | 97.826 | 99.989 | +6.82% | +0.14% | 0.71x | 0.0 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0478487 | 95.895 | 99.614 | +7.55% | +0.47% | 0.39x | 0.8 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BCH/USD | 174.29 | 93.337 | 87.347 | +10.41% | +0.44% | 1.38x | 6.3 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0114 | 93.129 | 97.756 | +7.12% | +0.69% | 0.19x | 4.5 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BNB/USD | 451.32 | 91.444 | 87.986 | +6.26% | +0.52% | 1.09x | 3.3 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 153.5681 | 91.138 | 95.055 | +6.55% | +0.21% | 0.51x | 9.9 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 61.8 | 88.570 | 89.166 | +5.23% | +0.23% | 0.83x | 4.9 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77001 | 86.458 | 86.209 | +4.47% | +0.35% | 0.85x | 0.1 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 12 | STRK/USD | 0.07001 | 83.157 | 90.684 | +10.20% | -1.60% | 1.05x | 18.6 | 2026-12-06T14:16:46.333895+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 45963.5 | +0.14% | 0.71x |
| 2 | XDG/USD | 99.614 | 0.0478487 | +0.47% | 0.39x |
| 3 | SOL/USD | 99.177 | 60.74 | +0.49% | 1.18x |
| 4 | ETH/USD | 99.122 | 1423.4 | +0.77% | 1.41x |
| 5 | INJ/USD | 98.152 | 5.409 | +0.56% | 9.88x |
| 6 | UNI/USD | 97.756 | 4.0114 | +0.69% | 0.19x |
| 7 | TAO/USD | 95.055 | 153.5681 | +0.21% | 0.51x |
| 8 | STRK/USD | 90.684 | 0.07001 | -1.60% | 1.05x |
| 9 | HYPE/USD | 89.166 | 61.8 | +0.23% | 0.83x |
| 10 | BNB/USD | 87.986 | 451.32 | +0.52% | 1.09x |
| 11 | BCH/USD | 87.347 | 174.29 | +0.44% | 1.38x |
| 12 | XRP/USD | 86.209 | 0.77001 | +0.35% | 0.85x |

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

- Persisted scans: 3255; predictions: 30021; observations: 1974131.
- Matured sampled outcomes across 1/6/24/48h: 84228; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 534 (sampled only; not a success-rate estimate).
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

**Writer:** 47659667279 · **Generation:** 3255 · **Legacy run:** 47659667279
**Main quote time:** 2026-12-06T14:16:54.655611+00:00 · **Legacy report time:** 2026-12-06T14:17:25.267008+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.409 | 115.94 | +0.56% | 9.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1423.4 | 107.10 | +0.77% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 60.74 | 103.46 | +0.49% | 1.18x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 45963.5 | 97.83 | +0.14% | 0.71x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD | 0.0478487 | 95.89 | +0.47% | 0.39x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 6 | BCH/USD ⭐ | 174.29 | 93.34 | +0.44% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 4.0114 | 93.13 | +0.69% | 0.19x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 8 | BNB/USD ⭐ | 451.32 | 91.44 | +0.52% | 1.09x | STRONG 91/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 153.5681 | 91.14 | +0.21% | 0.51x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 61.8 | 88.57 | +0.23% | 0.83x | STRONG 74/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.77001 | 86.46 | +0.35% | 0.85x | STRONG 73/100 | HIGH 62/100 | Watch |
| 12 | STRK/USD | 0.07001 | 83.16 | -1.60% | 1.05x | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1423.64 | 100.00 | +0.77% | 1.41x | 75924 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | INJ/USD ⭐ | 5.413 | 100.00 | +0.56% | 9.88x | 20104 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.9404 | 95.97 | +0.98% | 3.42x | 31760 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.71 | 95.62 | +0.49% | 1.18x | 66116 | STRONG 93/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD | 7.51768 | 88.20 | +0.70% | 1.27x | 16207 | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | BNB/USD ⭐ | 451.32 | 87.55 | +0.52% | 1.09x | 9815 | STRONG 89/100 | HIGH 62/100 | Watch |
| 7 | BCH/USD ⭐ | 174.29 | 86.81 | +0.44% | 1.38x | 7127 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, ETH/USD, SOL/USD, BCH/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
