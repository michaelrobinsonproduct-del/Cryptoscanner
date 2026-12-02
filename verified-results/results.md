# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:43:38.770401+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46826364140
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 978f280095574ac10bb6b02c9d4390357165fdd4 (atomic ledger/results publication)
**Ledger generation:** 2695 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1458 | 89.057 | 62.235 | +8.40% | +2.36% | 3.65x | 27.5 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ETH/USD | 1667.97 | 72.189 | 57.632 | +0.38% | -0.09% | 4.59x | 0.1 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 400.57 | 67.148 | 70.611 | +3.19% | +0.13% | 0.59x | 13.5 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0593682 | 66.678 | 59.136 | +1.17% | -0.13% | 1.82x | 1.2 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 59884.7 | 64.126 | 57.907 | +0.42% | -0.06% | 1.65x | 0.0 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 567.46 | 52.809 | 38.020 | +0.33% | -0.04% | 4.10x | 2.5 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.290521 | 51.812 | 47.799 | +0.78% | -0.06% | 1.43x | 0.6 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8257 | 51.641 | 49.515 | +0.26% | +0.43% | 1.00x | 14.5 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 9 | QNT/USD | 147.73 | 51.241 | 53.083 | +3.02% | +0.65% | 0.49x | 9.5 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XAUT/USD | 3603.9 | 43.784 | 36.791 | +0.41% | +0.22% | 1.59x | 0.8 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PEAQ/USD | 0.02411 | 39.961 | 46.440 | +3.12% | -0.62% | 0.66x | 12.4 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | SKY/USD | 0.05167 | 39.897 | 44.352 | +1.75% | -0.02% | 0.56x | 5.8 | 2026-12-02T06:43:30.741085+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 70.611 | 400.57 | +0.13% | 0.59x |
| 2 | CT/USD | 62.235 | 0.1458 | +2.36% | 3.65x |
| 3 | XDG/USD | 59.136 | 0.0593682 | -0.13% | 1.82x |
| 4 | XBT/USD | 57.907 | 59884.7 | -0.06% | 1.65x |
| 5 | ETH/USD | 57.632 | 1667.97 | -0.09% | 4.59x |
| 6 | QNT/USD | 53.083 | 147.73 | +0.65% | 0.49x |
| 7 | TRUMP/USD | 49.515 | 0.8257 | +0.43% | 1.00x |
| 8 | TRX/USD | 47.799 | 0.290521 | -0.06% | 1.43x |
| 9 | PEAQ/USD | 46.440 | 0.02411 | -0.62% | 0.66x |
| 10 | SKY/USD | 44.352 | 0.05167 | -0.02% | 0.56x |
| 11 | BNB/USD | 38.020 | 567.46 | -0.04% | 4.10x |
| 12 | XAUT/USD | 36.791 | 3603.9 | +0.22% | 1.59x |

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

- Persisted scans: 2695; predictions: 24442; observations: 1633981.
- Matured sampled outcomes across 1/6/24/48h: 66365; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 285 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46826364140 · **Generation:** 2695 · **Legacy run:** 46826364140
**Main quote time:** 2026-12-02T06:43:38.770401+00:00 · **Legacy report time:** 2026-12-02T06:44:32.552953+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1458 | 89.06 | +2.36% | 3.65x | STRONG 100/100 | VERY_HIGH 79/100 | Watch |
| 2 | ETH/USD | 1667.97 | 72.19 | -0.09% | 4.59x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 400.57 | 67.15 | +0.13% | 0.59x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | XDG/USD | 0.0593682 | 66.68 | -0.13% | 1.82x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 59884.7 | 64.13 | -0.06% | 1.65x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 567.46 | 52.81 | -0.04% | 4.10x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.290521 | 51.81 | -0.06% | 1.43x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 8 | TRUMP/USD | 0.8257 | 51.64 | +0.43% | 1.00x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 9 | QNT/USD | 147.73 | 51.24 | +0.65% | 0.49x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XAUT/USD | 3603.9 | 43.78 | +0.22% | 1.59x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 11 | PEAQ/USD | 0.02411 | 39.96 | -0.62% | 0.66x | WEAK 20/100 | EXTREME 94/100 | Do nothing |
| 12 | SKY/USD | 0.05167 | 39.90 | -0.02% | 0.56x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02748 | 84.52 | +0.29% | 1.53x | 10162 | STRONG 77/100 | HIGH 67/100 | Consider small entry |
| 2 | CT/USD ⭐ | 0.1458 | 74.50 | +2.36% | 3.65x | 1299 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
