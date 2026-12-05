# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T14:40:53.496809+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47531304071
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f9c3edb5c73e9319e2880a2fd70edb5eb0e16271 (atomic ledger/results publication)
**Ledger generation:** 3135 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11485 | 112.443 | 91.289 | +9.10% | +1.23% | 2.75x | 17.4 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.0742 | 91.956 | 84.326 | +8.42% | -1.47% | 3.53x | 1.3 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | VVV/USD | 23.202 | 82.131 | 93.743 | +7.32% | -1.35% | 0.51x | 12.5 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.0418 | 70.966 | 61.283 | +4.50% | -1.06% | 3.53x | 11.9 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ASTER/USD | 0.37436 | 70.567 | 78.159 | +9.96% | -0.71% | 0.60x | 14.7 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | PEPE/USD | 2.85e-06 | 68.412 | 67.106 | +2.48% | -1.35% | 1.81x | 10.5 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.106037 | 65.750 | 67.895 | +2.21% | -0.92% | 1.25x | 5.2 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TON/USD | 0.732 | 62.923 | 72.214 | +6.55% | -0.68% | 0.41x | 27.3 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04471 | 54.899 | 63.742 | +1.57% | -1.56% | 0.90x | 4.5 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | CT/USD | 0.1348 | 54.358 | 65.619 | +8.62% | -0.59% | 0.17x | 22.2 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.65795 | 53.724 | 55.423 | +0.27% | +0.00% | 0.83x | 2.9 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.7185 | 49.066 | 52.478 | +4.25% | -0.65% | 0.98x | 27.8 | 2026-12-05T14:40:45.379377+00:00 | Not calibrated | WEAK 20/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.743 | 23.202 | -1.35% | 0.51x |
| 2 | ALGO/USD | 91.289 | 0.11485 | +1.23% | 2.75x |
| 3 | USELESS/USD | 84.326 | 0.0742 | -1.47% | 3.53x |
| 4 | ASTER/USD | 78.159 | 0.37436 | -0.71% | 0.60x |
| 5 | TON/USD | 72.214 | 0.732 | -0.68% | 0.41x |
| 6 | XLM/USD | 67.895 | 0.106037 | -0.92% | 1.25x |
| 7 | PEPE/USD | 67.106 | 2.85e-06 | -1.35% | 1.81x |
| 8 | CT/USD | 65.619 | 0.1348 | -0.59% | 0.17x |
| 9 | HBAR/USD | 63.742 | 0.04471 | -1.56% | 0.90x |
| 10 | SKY/USD | 61.283 | 0.0418 | -1.06% | 3.53x |
| 11 | AUD/USD | 55.423 | 0.65795 | +0.00% | 0.83x |
| 12 | TRUMP/USD | 52.478 | 0.7185 | -0.65% | 0.98x |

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

- Persisted scans: 3135; predictions: 28591; observations: 1901291.
- Matured sampled outcomes across 1/6/24/48h: 79136; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47531304071 · **Generation:** 3135 · **Legacy run:** 47531304071
**Main quote time:** 2026-12-05T14:40:53.496809+00:00 · **Legacy report time:** 2026-12-05T14:41:19.652409+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11485 | 112.44 | +1.23% | 2.75x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | USELESS/USD | 0.0742 | 91.96 | -1.47% | 3.53x | STRONG 76/100 | HIGH 65/100 | Do nothing |
| 3 | VVV/USD | 23.202 | 82.13 | -1.35% | 0.51x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 4 | SKY/USD | 0.0418 | 70.97 | -1.06% | 3.53x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 5 | ASTER/USD | 0.37436 | 70.57 | -0.71% | 0.60x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 6 | PEPE/USD | 2.85e-06 | 68.41 | -1.35% | 1.81x | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | XLM/USD | 0.106037 | 65.75 | -0.92% | 1.25x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | TON/USD | 0.732 | 62.92 | -0.68% | 0.41x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 9 | HBAR/USD | 0.04471 | 54.90 | -1.56% | 0.90x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | CT/USD | 0.1348 | 54.36 | -0.59% | 0.17x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 11 | AUD/USD | 0.65795 | 53.72 | +0.00% | 0.83x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | TRUMP/USD | 0.7185 | 49.07 | -0.65% | 0.98x | WEAK 20/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11449 | 95.71 | +1.23% | 2.75x | 37962 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
