# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T18:21:35.986072+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50123571037
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e8f744ec180e5e457ddad47bab594b805aeaeb7 (atomic ledger/results publication)
**Ledger generation:** 4515 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03502 | 111.415 | 94.985 | +7.72% | +0.29% | 3.31x | 2.9 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5765 | 101.525 | 98.265 | +9.41% | -0.19% | 1.42x | 3.5 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.77679 | 100.111 | 97.028 | +6.01% | -0.18% | 1.40x | 0.1 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0475773 | 100.088 | 90.092 | +8.07% | -0.01% | 2.01x | 0.0 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 58.29 | 99.851 | 99.142 | +7.65% | -0.09% | 1.11x | 1.7 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.129831 | 96.413 | 97.149 | +7.79% | +0.04% | 0.91x | 5.7 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 46289.2 | 95.859 | 91.728 | +5.25% | +0.17% | 1.33x | 0.0 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1486.91 | 95.531 | 99.966 | +9.43% | -0.11% | 0.61x | 0.1 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LINK/USD | 7.6303 | 95.176 | 98.329 | +9.69% | +0.21% | 0.58x | 3.3 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 163.9932 | 92.761 | 97.683 | +8.45% | +0.39% | 0.31x | 4.6 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.861e-06 | 91.936 | 95.624 | +6.28% | -0.18% | 0.72x | 5.2 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | AAVE/USD | 94.16 | 91.898 | 92.122 | +9.11% | +0.66% | 0.65x | 3.2 | 2026-12-17T18:21:27.781573+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1486.91 | -0.11% | 0.61x |
| 2 | SOL/USD | 99.142 | 58.29 | -0.09% | 1.11x |
| 3 | LINK/USD | 98.329 | 7.6303 | +0.21% | 0.58x |
| 4 | SUI/USD | 98.265 | 0.5765 | -0.19% | 1.42x |
| 5 | TAO/USD | 97.683 | 163.9932 | +0.39% | 0.31x |
| 6 | ADA/USD | 97.149 | 0.129831 | +0.04% | 0.91x |
| 7 | XRP/USD | 97.028 | 0.77679 | -0.18% | 1.40x |
| 8 | PEPE/USD | 95.624 | 3.861e-06 | -0.18% | 0.72x |
| 9 | NIGHT/USD | 94.985 | 0.03502 | +0.29% | 3.31x |
| 10 | AAVE/USD | 92.122 | 94.16 | +0.66% | 0.65x |
| 11 | XBT/USD | 91.728 | 46289.2 | +0.17% | 1.33x |
| 12 | XDG/USD | 90.092 | 0.0475773 | -0.01% | 2.01x |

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

- Persisted scans: 4515; predictions: 44052; observations: 2728987.
- Matured sampled outcomes across 1/6/24/48h: 130602; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50123571037 · **Generation:** 4515 · **Legacy run:** 50123571037
**Main quote time:** 2026-12-17T18:21:35.986072+00:00 · **Legacy report time:** 2026-12-17T18:22:02.192466+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03502 | 111.41 | +0.29% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD | 0.5765 | 101.53 | -0.19% | 1.42x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.77679 | 100.11 | -0.18% | 1.40x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0475773 | 100.09 | -0.01% | 2.01x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 58.29 | 99.85 | -0.09% | 1.11x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.129831 | 96.41 | +0.04% | 0.91x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 46289.2 | 95.86 | +0.17% | 1.33x | STRONG 93/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1486.91 | 95.53 | -0.11% | 0.61x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | LINK/USD | 7.6303 | 95.18 | +0.21% | 0.58x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 163.9932 | 92.76 | +0.39% | 0.31x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.861e-06 | 91.94 | -0.18% | 0.72x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 12 | AAVE/USD | 94.16 | 91.90 | +0.66% | 0.65x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03501 | 100.00 | +0.29% | 3.31x | 20035 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46245.6 | 100.00 | +0.17% | 1.33x | 177897 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 679.38 | 93.67 | +0.35% | 1.44x | 25645 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.3449 | 93.14 | +0.13% | 1.82x | 15246 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
