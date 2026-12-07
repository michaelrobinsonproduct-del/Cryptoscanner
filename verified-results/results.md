# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:08:15.649177+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47816323159
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ec7fa028b4408299e6f6c72c28afeaad4add7674 (atomic ledger/results publication)
**Ledger generation:** 3385 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.644e-06 | 95.284 | 80.559 | +3.85% | -0.06% | 4.14x | 2.7 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 313.89 | 94.715 | 78.504 | +5.25% | +0.24% | 4.97x | 26.5 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | KAS/USD | 0.02733 | 93.350 | 65.014 | +4.75% | +2.67% | 9.87x | 18.3 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1473.23 | 89.560 | 75.062 | +2.97% | -0.10% | 3.04x | 1.5 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79586 | 76.794 | 79.199 | +3.47% | -0.46% | 0.99x | 0.1 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.13053 | 76.291 | 61.302 | +1.27% | -0.00% | 6.81x | 5.2 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04638 | 75.319 | 58.050 | +2.20% | +0.45% | 24.10x | 2.2 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 61.8 | 73.570 | 60.822 | +1.06% | -0.45% | 3.25x | 3.2 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SPACE/USD | 0.005036 | 67.960 | 62.559 | +6.24% | -0.22% | 1.65x | 23.9 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | WEAK 44/100 | EXTREME 85/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.56842 | 67.503 | 53.688 | +0.31% | -0.24% | 4.50x | 7.0 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 47335.3 | 66.479 | 67.596 | +2.05% | -0.27% | 1.02x | 3.5 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 12 | TAO/USD | 155.6331 | 65.770 | 52.520 | +0.30% | -0.35% | 3.78x | 9.2 | 2026-12-07T12:08:08.105929+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 80.559 | 3.644e-06 | -0.06% | 4.14x |
| 2 | XRP/USD | 79.199 | 0.79586 | -0.46% | 0.99x |
| 3 | XMR/USD | 78.504 | 313.89 | +0.24% | 4.97x |
| 4 | ETH/USD | 75.062 | 1473.23 | -0.10% | 3.04x |
| 5 | XBT/USD | 67.596 | 47335.3 | -0.27% | 1.02x |
| 6 | KAS/USD | 65.014 | 0.02733 | +2.67% | 9.87x |
| 7 | SPACE/USD | 62.559 | 0.005036 | -0.22% | 1.65x |
| 8 | ADA/USD | 61.302 | 0.13053 | -0.00% | 6.81x |
| 9 | SOL/USD | 60.822 | 61.8 | -0.45% | 3.25x |
| 10 | NIGHT/USD | 58.050 | 0.04638 | +0.45% | 24.10x |
| 11 | LINK/USD | 53.688 | 7.56842 | -0.24% | 4.50x |
| 12 | TAO/USD | 52.520 | 155.6331 | -0.35% | 3.78x |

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

- Persisted scans: 3385; predictions: 31544; observations: 2053144.
- Matured sampled outcomes across 1/6/24/48h: 89633; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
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

**Writer:** 47816323159 · **Generation:** 3385 · **Legacy run:** 47816323159
**Main quote time:** 2026-12-07T12:08:15.649177+00:00 · **Legacy report time:** 2026-12-07T12:08:50.529291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.644e-06 | 95.28 | -0.06% | 4.14x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 313.89 | 94.72 | +0.24% | 4.97x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | KAS/USD ⭐ | 0.02733 | 93.35 | +2.67% | 9.87x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ETH/USD | 1473.23 | 89.56 | -0.10% | 3.04x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.79586 | 76.79 | -0.46% | 0.99x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.13053 | 76.29 | -0.00% | 6.81x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.04638 | 75.32 | +0.45% | 24.10x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 61.8 | 73.57 | -0.45% | 3.25x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | SPACE/USD | 0.005036 | 67.96 | -0.22% | 1.65x | WEAK 44/100 | EXTREME 85/100 | Do nothing |
| 10 | LINK/USD | 7.56842 | 67.50 | -0.24% | 4.50x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 47335.3 | 66.48 | -0.27% | 1.02x | WEAK 43/100 | HIGH 68/100 | Watch |
| 12 | TAO/USD | 155.6331 | 65.77 | -0.35% | 3.78x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 314.48 | 93.73 | +0.24% | 4.97x | 12376 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | KAS/USD ⭐ | 0.02733 | 92.54 | +2.67% | 9.87x | 7608 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | BCH/USD | 186.33 | 81.81 | +0.15% | 3.66x | 4167 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
