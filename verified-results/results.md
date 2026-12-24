# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T00:38:02.119852+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51473439125
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a4014e1842886f243903ad3377bc139e2710d49d (atomic ledger/results publication)
**Ledger generation:** 5214 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1530.27 | 54.397 | 57.430 | +0.38% | +0.27% | 0.56x | 0.4 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1272 | 44.151 | 41.883 | +0.95% | +0.47% | 0.99x | 15.7 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4433 | 33.100 | 31.596 | +0.78% | +0.10% | 1.10x | 20.1 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | FIGHT/USD | 0.02375 | 30.028 | 20.035 | +1.28% | -0.08% | 2.04x | 42.3 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.11663 | 25.707 | 28.567 | +0.47% | -0.04% | 0.74x | 21.5 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | WEAK 8/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | KAS/USD | 0.02287 | 20.659 | 25.219 | +0.31% | +0.40% | 0.35x | 17.5 | 2026-12-24T00:37:58.373505+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 57.430 | 1530.27 | +0.27% | 0.56x |
| 2 | ENA/USD | 41.883 | 0.1272 | +0.47% | 0.99x |
| 3 | PEARL/USD | 31.596 | 1.4433 | +0.10% | 1.10x |
| 4 | USELESS/USD | 28.567 | 0.11663 | -0.04% | 0.74x |
| 5 | KAS/USD | 25.219 | 0.02287 | +0.40% | 0.35x |
| 6 | FIGHT/USD | 20.035 | 0.02375 | -0.08% | 2.04x |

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

- Persisted scans: 5214; predictions: 50373; observations: 3148874.
- Matured sampled outcomes across 1/6/24/48h: 148685; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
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

**Writer:** 51473439125 · **Generation:** 5214 · **Legacy run:** 51473439125
**Main quote time:** 2026-12-24T00:38:02.119852+00:00 · **Legacy report time:** 2026-12-24T00:38:40.856137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1530.27 | 54.40 | +0.27% | 0.56x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 2 | ENA/USD | 0.1272 | 44.15 | +0.47% | 0.99x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4433 | 33.10 | +0.10% | 1.10x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 4 | FIGHT/USD | 0.02375 | 30.03 | -0.08% | 2.04x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 5 | USELESS/USD | 0.11663 | 25.71 | -0.04% | 0.74x | WEAK 8/100 | EXTREME 93/100 | Do nothing |
| 6 | KAS/USD | 0.02287 | 20.66 | +0.40% | 0.35x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 169.1729 | 51.70 | +0.22% | 3.30x | 10048 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 32.651 | 50.24 | +0.77% | 2.51x | 8154 | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4387 | 44.09 | +0.10% | 1.10x | 9872 | MODERATE 57/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
