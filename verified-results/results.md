# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T17:26:52.698952+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47678937805
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8f1844747271ad2f122cddd7931969572eb9a0b1 (atomic ledger/results publication)
**Ledger generation:** 3274 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0048 | 107.651 | 96.039 | +6.94% | -0.68% | 5.04x | 4.7 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 62.02 | 104.071 | 99.194 | +9.67% | -0.77% | 1.87x | 1.6 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 46575.2 | 96.072 | 99.989 | +8.24% | -0.64% | 0.93x | 0.0 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1443.39 | 94.888 | 99.965 | +8.70% | -0.70% | 0.84x | 0.1 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LINK/USD | 7.57419 | 94.885 | 83.785 | +4.17% | -0.78% | 4.72x | 0.8 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | INJ/USD | 5.411 | 91.530 | 99.078 | +10.90% | -1.04% | 0.77x | 1.8 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | TAO/USD | 156.3136 | 87.316 | 96.227 | +8.46% | -1.29% | 0.75x | 7.5 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0488618 | 86.691 | 99.826 | +9.82% | -1.06% | 0.21x | 0.3 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5905 | 84.655 | 90.116 | +5.26% | -0.67% | 0.79x | 3.4 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HYPE/USD | 61.64 | 83.719 | 88.062 | +4.95% | -0.68% | 0.91x | 3.2 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.692 | 82.422 | 88.301 | +6.45% | -0.80% | 0.81x | 5.3 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04507 | 82.091 | 78.687 | +4.47% | -0.95% | 1.81x | 2.2 | 2026-12-06T17:26:45.064118+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46575.2 | -0.64% | 0.93x |
| 2 | ETH/USD | 99.965 | 1443.39 | -0.70% | 0.84x |
| 3 | XDG/USD | 99.826 | 0.0488618 | -1.06% | 0.21x |
| 4 | SOL/USD | 99.194 | 62.02 | -0.77% | 1.87x |
| 5 | INJ/USD | 99.078 | 5.411 | -1.04% | 0.77x |
| 6 | TAO/USD | 96.227 | 156.3136 | -1.29% | 0.75x |
| 7 | UNI/USD | 96.039 | 4.0048 | -0.68% | 5.04x |
| 8 | SUI/USD | 90.116 | 0.5905 | -0.67% | 0.79x |
| 9 | AVAX/USD | 88.301 | 5.692 | -0.80% | 0.81x |
| 10 | HYPE/USD | 88.062 | 61.64 | -0.68% | 0.91x |
| 11 | LINK/USD | 83.785 | 7.57419 | -0.78% | 4.72x |
| 12 | NIGHT/USD | 78.687 | 0.04507 | -0.95% | 1.81x |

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

- Persisted scans: 3274; predictions: 30249; observations: 1985664.
- Matured sampled outcomes across 1/6/24/48h: 84993; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 565 (sampled only; not a success-rate estimate).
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

**Writer:** 47678937805 · **Generation:** 3274 · **Legacy run:** 47678937805
**Main quote time:** 2026-12-06T17:26:52.698952+00:00 · **Legacy report time:** 2026-12-06T17:27:19.782786+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.0048 | 107.65 | -0.68% | 5.04x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 62.02 | 104.07 | -0.77% | 1.87x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 46575.2 | 96.07 | -0.64% | 0.93x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1443.39 | 94.89 | -0.70% | 0.84x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | LINK/USD | 7.57419 | 94.89 | -0.78% | 4.72x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | INJ/USD | 5.411 | 91.53 | -1.04% | 0.77x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 7 | TAO/USD | 156.3136 | 87.32 | -1.29% | 0.75x | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | XDG/USD | 0.0488618 | 86.69 | -1.06% | 0.21x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 9 | SUI/USD | 0.5905 | 84.66 | -0.67% | 0.79x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 10 | HYPE/USD | 61.64 | 83.72 | -0.68% | 0.91x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 11 | AVAX/USD | 5.692 | 82.42 | -0.80% | 0.81x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 12 | NIGHT/USD | 0.04507 | 82.09 | -0.95% | 1.81x | MODERATE 61/100 | HIGH 61/100 | Watch |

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
