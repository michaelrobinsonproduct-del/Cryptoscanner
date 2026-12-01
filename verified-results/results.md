# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:32:54.533408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46703754071
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 943af35e1d149f9a816c33a5f85bf9dd01706920 (atomic ledger/results publication)
**Ledger generation:** 2616 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2835 | 102.370 | 85.746 | +4.65% | +0.32% | 4.23x | 3.7 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BILL/USD | 0.004418 | 81.035 | 65.582 | +7.13% | +0.09% | 3.45x | 20.4 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | SKY/USD | 0.05268 | 78.822 | 73.405 | +5.72% | -0.09% | 1.59x | 5.7 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 25.021 | 78.215 | 67.752 | +2.65% | -0.91% | 7.51x | 6.4 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002915 | 76.493 | 77.823 | +4.00% | +0.38% | 0.68x | 10.3 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1084 | 74.029 | 71.865 | +4.43% | +0.28% | 1.08x | 18.5 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.56 | 73.820 | 60.346 | +0.87% | -0.31% | 6.88x | 1.5 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ZEC/USD | 852.22 | 64.938 | 61.875 | +1.09% | +0.08% | 1.27x | 1.5 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 60579.6 | 61.991 | 67.238 | +1.75% | -0.22% | 0.59x | 0.0 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95329 | 60.425 | 63.315 | +1.21% | +0.10% | 0.66x | 0.3 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.681 | 59.078 | 66.609 | +1.76% | -0.19% | 0.34x | 1.5 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1685.01 | 57.601 | 63.377 | +1.29% | -0.16% | 0.50x | 1.4 | 2026-12-01T17:32:46.081846+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 85.746 | 3.2835 | +0.32% | 4.23x |
| 2 | PUMP/USD | 77.823 | 0.002915 | +0.38% | 0.68x |
| 3 | SKY/USD | 73.405 | 0.05268 | -0.09% | 1.59x |
| 4 | ENA/USD | 71.865 | 0.1084 | +0.28% | 1.08x |
| 5 | VVV/USD | 67.752 | 25.021 | -0.91% | 7.51x |
| 6 | XBT/USD | 67.238 | 60579.6 | -0.22% | 0.59x |
| 7 | SUI/USD | 66.609 | 0.681 | -0.19% | 0.34x |
| 8 | BILL/USD | 65.582 | 0.004418 | +0.09% | 3.45x |
| 9 | ETH/USD | 63.377 | 1685.01 | -0.16% | 0.50x |
| 10 | XRP/USD | 63.315 | 0.95329 | +0.10% | 0.66x |
| 11 | ZEC/USD | 61.875 | 852.22 | +0.08% | 1.27x |
| 12 | HYPE/USD | 60.346 | 68.56 | -0.31% | 6.88x |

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

- Persisted scans: 2616; predictions: 23588; observations: 1585712.
- Matured sampled outcomes across 1/6/24/48h: 62879; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 207 (sampled only; not a success-rate estimate).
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

**Writer:** 46703754071 · **Generation:** 2616 · **Legacy run:** 46703754071
**Main quote time:** 2026-12-01T17:32:54.533408+00:00 · **Legacy report time:** 2026-12-01T17:34:08.026346+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2835 | 102.37 | +0.32% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD | 0.004418 | 81.03 | +0.09% | 3.45x | STRONG 76/100 | VERY_HIGH 79/100 | Watch |
| 3 | SKY/USD | 0.05268 | 78.82 | -0.09% | 1.59x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 4 | VVV/USD | 25.021 | 78.22 | -0.91% | 7.51x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD | 0.002915 | 76.49 | +0.38% | 0.68x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1084 | 74.03 | +0.28% | 1.08x | STRONG 77/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 68.56 | 73.82 | -0.31% | 6.88x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | ZEC/USD | 852.22 | 64.94 | +0.08% | 1.27x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD | 60579.6 | 61.99 | -0.22% | 0.59x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.95329 | 60.43 | +0.10% | 0.66x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.681 | 59.08 | -0.19% | 0.34x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1685.01 | 57.60 | -0.16% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2821 | 100.00 | +0.32% | 4.23x | 18899 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1084 | 83.19 | +0.28% | 1.08x | 5069 | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | USELESS/USD | 0.09585 | 77.61 | +0.09% | 1.22x | 5152 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** NEAR/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
