# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T01:58:34.495440+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53071640437
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0e8ed349677f0126a7db9b7d4f9d7822e7e33e08 (atomic ledger/results publication)
**Ledger generation:** 6106 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.13716 | 62.318 | 46.222 | +2.10% | +0.22% | 2.95x | 11.7 | 2027-01-01T01:58:27.140174+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006157 | 58.170 | 46.485 | +2.94% | -0.66% | 3.63x | 9.7 | 2027-01-01T01:58:27.140174+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | SHIB/USD | 2.968e-06 | 35.725 | 33.688 | +0.34% | -0.03% | 1.22x | 6.7 | 2027-01-01T01:58:27.140174+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 4 | SEI/USD | 0.02987 | 33.547 | 34.261 | +1.08% | -0.03% | 0.95x | 10.1 | 2027-01-01T01:58:27.140174+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4097 | 32.302 | 36.638 | +0.69% | -0.05% | 0.59x | 7.8 | 2027-01-01T01:58:27.140174+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 46.485 | 0.006157 | -0.66% | 3.63x |
| 2 | ONDO/USD | 46.222 | 0.13716 | +0.22% | 2.95x |
| 3 | PEARL/USD | 36.638 | 1.4097 | -0.05% | 0.59x |
| 4 | SEI/USD | 34.261 | 0.02987 | -0.03% | 0.95x |
| 5 | SHIB/USD | 33.688 | 2.968e-06 | -0.03% | 1.22x |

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

- Persisted scans: 6106; predictions: 59182; observations: 3687679.
- Matured sampled outcomes across 1/6/24/48h: 183253; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1349 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53071640437 · **Generation:** 6106 · **Legacy run:** 53071640437
**Main quote time:** 2027-01-01T01:58:34.495440+00:00 · **Legacy report time:** 2027-01-01T01:59:13.082448+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.13716 | 62.32 | +0.22% | 2.95x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | DRIFT/USD | 0.006157 | 58.17 | -0.66% | 3.63x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 3 | SHIB/USD | 2.968e-06 | 35.73 | -0.03% | 1.22x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 4 | SEI/USD | 0.02987 | 33.55 | -0.03% | 0.95x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | PEARL/USD | 1.4097 | 32.30 | -0.05% | 0.59x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.13716 | 60.08 | +0.22% | 2.95x | 8536 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | HBAR/USD | 0.04311 | 49.44 | +0.16% | 3.67x | 6521 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
