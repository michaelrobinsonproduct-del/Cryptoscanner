# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T07:33:04.748988+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46833074405
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a08a1cfecadba82e091460796acca17df5224c59 (atomic ledger/results publication)
**Ledger generation:** 2700 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 392.77 | 76.467 | 62.914 | +1.19% | -0.29% | 2.56x | 0.8 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CT/USD | 0.1476 | 74.170 | 59.170 | +9.74% | +0.00% | 3.18x | 33.9 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | MON/USD | 0.00925 | 71.346 | 80.209 | +7.31% | -0.43% | 0.33x | 10.8 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0592441 | 63.139 | 58.607 | +0.96% | +0.10% | 1.40x | 0.0 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XAUT/USD | 3602.6 | 52.570 | 36.973 | +0.37% | +0.12% | 5.53x | 0.3 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SPACE/USD | 0.006337 | 52.298 | 51.845 | +3.58% | +0.88% | 0.61x | 9.5 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | QNT/USD | 147.88 | 45.836 | 56.463 | +3.12% | -0.32% | 0.10x | 6.1 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | FIGHT/USD | 0.0261 | 45.154 | 57.669 | +4.36% | -1.24% | 0.37x | 42.2 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.2904 | 41.605 | 46.857 | +0.74% | -0.02% | 0.48x | 1.0 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.095623 | 41.389 | 43.793 | +1.98% | -0.79% | 1.16x | 6.1 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1374 | 39.505 | 30.343 | +0.44% | +0.15% | 1.84x | 7.3 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SKY/USD | 0.0514 | 38.847 | 39.595 | +1.22% | -0.04% | 0.94x | 7.8 | 2026-12-02T07:32:55.925597+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.209 | 0.00925 | -0.43% | 0.33x |
| 2 | XMR/USD | 62.914 | 392.77 | -0.29% | 2.56x |
| 3 | CT/USD | 59.170 | 0.1476 | +0.00% | 3.18x |
| 4 | XDG/USD | 58.607 | 0.0592441 | +0.10% | 1.40x |
| 5 | FIGHT/USD | 57.669 | 0.0261 | -1.24% | 0.37x |
| 6 | QNT/USD | 56.463 | 147.88 | -0.32% | 0.10x |
| 7 | SPACE/USD | 51.845 | 0.006337 | +0.88% | 0.61x |
| 8 | TRX/USD | 46.857 | 0.2904 | -0.02% | 0.48x |
| 9 | CAP/USD | 43.793 | 0.095623 | -0.79% | 1.16x |
| 10 | SKY/USD | 39.595 | 0.0514 | -0.04% | 0.94x |
| 11 | XAUT/USD | 36.973 | 3602.6 | +0.12% | 5.53x |
| 12 | WIF/USD | 30.343 | 0.1374 | +0.15% | 1.84x |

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

- Persisted scans: 2700; predictions: 24497; observations: 1637036.
- Matured sampled outcomes across 1/6/24/48h: 66574; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 288 (sampled only; not a success-rate estimate).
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

**Writer:** 46833074405 · **Generation:** 2700 · **Legacy run:** 46833074405
**Main quote time:** 2026-12-02T07:33:04.748988+00:00 · **Legacy report time:** 2026-12-02T07:34:09.867088+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 392.77 | 76.47 | -0.29% | 2.56x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | CT/USD | 0.1476 | 74.17 | +0.00% | 3.18x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 3 | MON/USD | 0.00925 | 71.35 | -0.43% | 0.33x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0592441 | 63.14 | +0.10% | 1.40x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | XAUT/USD | 3602.6 | 52.57 | +0.12% | 5.53x | STRONG 71/100 | HIGH 60/100 | Watch |
| 6 | SPACE/USD | 0.006337 | 52.30 | +0.88% | 0.61x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 7 | QNT/USD | 147.88 | 45.84 | -0.32% | 0.10x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | FIGHT/USD | 0.0261 | 45.15 | -1.24% | 0.37x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 9 | TRX/USD | 0.2904 | 41.61 | -0.02% | 0.48x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CAP/USD | 0.095623 | 41.39 | -0.79% | 1.16x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | WIF/USD | 0.1374 | 39.51 | +0.15% | 1.84x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 12 | SKY/USD | 0.0514 | 38.85 | -0.04% | 0.94x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0592686 | 63.16 | +0.10% | 1.40x | 6422 | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1663.79 | 55.86 | +0.08% | 1.55x | 46279 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 59726.6 | 54.91 | +0.13% | 1.18x | 151015 | MODERATE 52/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
