# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T16:23:36.161010+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53323072477
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d569c274e0ffd563b4e2ac64532a7e5204155ed9 (atomic ledger/results publication)
**Ledger generation:** 6263 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 35.389 | 96.258 | 77.889 | +9.01% | +2.57% | 1.55x | 28.4 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | GRASS/USD | 0.3631 | 71.849 | 69.974 | +6.61% | +0.64% | 0.87x | 16.6 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.394 | 50.151 | 49.187 | +1.92% | -0.17% | 1.18x | 12.6 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | STRK/USD | 0.0733 | 49.485 | 53.145 | +0.41% | +0.08% | 0.59x | 8.2 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.09968 | 35.898 | 39.182 | +0.37% | +0.31% | 0.52x | 5.0 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZBCN/USD | 0.001284 | 13.748 | 18.484 | +1.02% | -0.08% | 0.57x | 39.0 | 2027-01-02T16:23:31.790460+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DASH/USD | 77.889 | 35.389 | +2.57% | 1.55x |
| 2 | GRASS/USD | 69.974 | 0.3631 | +0.64% | 0.87x |
| 3 | STRK/USD | 53.145 | 0.0733 | +0.08% | 0.59x |
| 4 | LIGHTER/USD | 49.187 | 2.394 | -0.17% | 1.18x |
| 5 | CC/USD | 39.182 | 0.09968 | +0.31% | 0.52x |
| 6 | ZBCN/USD | 18.484 | 0.001284 | -0.08% | 0.57x |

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

- Persisted scans: 6263; predictions: 60536; observations: 3782816.
- Matured sampled outcomes across 1/6/24/48h: 190136; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53323072477 · **Generation:** 6263 · **Legacy run:** 53323072477
**Main quote time:** 2027-01-02T16:23:36.161010+00:00 · **Legacy report time:** 2027-01-02T16:24:14.823860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 35.389 | 96.26 | +2.57% | 1.55x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | GRASS/USD | 0.3631 | 71.85 | +0.64% | 0.87x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 3 | LIGHTER/USD | 2.394 | 50.15 | -0.17% | 1.18x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | STRK/USD | 0.0733 | 49.49 | +0.08% | 0.59x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.09968 | 35.90 | +0.31% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZBCN/USD | 0.001284 | 13.75 | -0.08% | 0.57x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 35.677 | 90.27 | +2.57% | 1.55x | 4118 | STRONG 90/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
