# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:53:02.252756+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52476051693
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bbae3e5fe705091121caebcb8ef1a828ad53a57a (atomic ledger/results publication)
**Ledger generation:** 5774 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2171 | 70.261 | 56.654 | +0.49% | -0.28% | 4.10x | 3.6 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00041025 | 67.050 | 62.121 | +10.34% | -0.20% | 1.59x | 29.9 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | VVV/USD | 37.605 | 59.466 | 66.622 | +2.42% | -0.69% | 0.63x | 10.7 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.285854 | 54.934 | 40.388 | +0.55% | -0.09% | 3.48x | 2.2 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.09795 | 50.727 | 51.709 | +3.45% | +0.66% | 0.57x | 11.2 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.02981 | 49.897 | 50.183 | +3.01% | -0.23% | 1.09x | 3.4 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.0458 | 49.635 | 43.398 | +0.79% | -0.15% | 1.70x | 4.4 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.72255 | 47.649 | 44.194 | +0.62% | +0.12% | 1.28x | 7.1 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | MODERATE 49/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 4.6501 | 34.861 | 40.740 | +0.28% | -0.21% | 0.52x | 5.8 | 2026-12-29T07:52:54.973522+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.622 | 37.605 | -0.69% | 0.63x |
| 2 | AKE/USD | 62.121 | 0.00041025 | -0.20% | 1.59x |
| 3 | NEAR/USD | 56.654 | 2.2171 | -0.28% | 4.10x |
| 4 | TRUST/USD | 51.709 | 0.09795 | +0.66% | 0.57x |
| 5 | ZAMA/USD | 50.183 | 0.02981 | -0.23% | 1.09x |
| 6 | DGAI/USD | 44.194 | 0.72255 | +0.12% | 1.28x |
| 7 | HBAR/USD | 43.398 | 0.0458 | -0.15% | 1.70x |
| 8 | UNI/USD | 40.740 | 4.6501 | -0.21% | 0.52x |
| 9 | TRX/USD | 40.388 | 0.285854 | -0.09% | 3.48x |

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

- Persisted scans: 5774; predictions: 55388; observations: 3486890.
- Matured sampled outcomes across 1/6/24/48h: 168632; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1141 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52476051693 · **Generation:** 5774 · **Legacy run:** 52476051693
**Main quote time:** 2026-12-29T07:53:02.252756+00:00 · **Legacy report time:** 2026-12-29T07:53:38.533539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.2171 | 70.26 | -0.28% | 4.10x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | AKE/USD | 0.00041025 | 67.05 | -0.20% | 1.59x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 3 | VVV/USD | 37.605 | 59.47 | -0.69% | 0.63x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | TRX/USD | 0.285854 | 54.93 | -0.09% | 3.48x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | TRUST/USD | 0.09795 | 50.73 | +0.66% | 0.57x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 6 | ZAMA/USD | 0.02981 | 49.90 | -0.23% | 1.09x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 7 | HBAR/USD | 0.0458 | 49.63 | -0.15% | 1.70x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.72255 | 47.65 | +0.12% | 1.28x | MODERATE 49/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 4.6501 | 34.86 | -0.21% | 0.52x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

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
