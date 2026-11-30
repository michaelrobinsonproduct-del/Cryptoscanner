# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:42:10.330654+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46529262952
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c0be1cac427d4c2ccdcb7fdf3e4e2642470ead9b (atomic ledger/results publication)
**Ledger generation:** 2503 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.39967 | 99.280 | 69.601 | +7.69% | +2.94% | 4.28x | 21.8 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ZEC/USD | 814.78 | 90.329 | 94.661 | +8.58% | -0.78% | 0.96x | 10.7 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.0356 | 87.476 | 74.147 | +2.76% | -0.33% | 7.45x | 0.3 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | RE/USD | 0.22197 | 86.476 | 69.541 | +11.85% | +0.39% | 7.21x | 19.9 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0587102 | 84.189 | 70.026 | +2.22% | -0.17% | 6.20x | 0.0 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 71.56 | 69.987 | 56.657 | +0.34% | -0.33% | 5.23x | 1.4 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.6509 | 68.609 | 55.522 | +3.20% | -0.38% | 14.52x | 1.5 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.45 | 67.729 | 57.325 | +3.10% | -0.57% | 2.32x | 4.2 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.499 | 66.219 | 52.983 | +1.77% | -0.35% | 10.12x | 3.1 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SPACE/USD | 0.006061 | 65.211 | 72.859 | +11.99% | -0.67% | 0.57x | 8.2 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04984 | 63.786 | 77.001 | +6.38% | -0.83% | 0.10x | 8.0 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | HYPE/USD | 66.24 | 58.370 | 57.315 | +0.55% | -0.63% | 1.42x | 3.0 | 2026-11-30T22:42:02.115232+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.661 | 814.78 | -0.78% | 0.96x |
| 2 | SKY/USD | 77.001 | 0.04984 | -0.83% | 0.10x |
| 3 | NEAR/USD | 74.147 | 3.0356 | -0.33% | 7.45x |
| 4 | SPACE/USD | 72.859 | 0.006061 | -0.67% | 0.57x |
| 5 | XDG/USD | 70.026 | 0.0587102 | -0.17% | 6.20x |
| 6 | DRV/USD | 69.601 | 0.39967 | +2.94% | 4.28x |
| 7 | RE/USD | 69.541 | 0.22197 | +0.39% | 7.21x |
| 8 | AAVE/USD | 57.325 | 94.45 | -0.57% | 2.32x |
| 9 | HYPE/USD | 57.315 | 66.24 | -0.63% | 1.42x |
| 10 | SOL/USD | 56.657 | 71.56 | -0.33% | 5.23x |
| 11 | DOT/USD | 55.522 | 0.6509 | -0.38% | 14.52x |
| 12 | AVAX/USD | 52.983 | 6.499 | -0.35% | 10.12x |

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

- Persisted scans: 2503; predictions: 22332; observations: 1516778.
- Matured sampled outcomes across 1/6/24/48h: 58353; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46529262952 · **Generation:** 2503 · **Legacy run:** 46529262952
**Main quote time:** 2026-11-30T22:42:10.330654+00:00 · **Legacy report time:** 2026-11-30T22:43:17.181799+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.39967 | 99.28 | +2.94% | 4.28x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZEC/USD | 814.78 | 90.33 | -0.78% | 0.96x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 3 | NEAR/USD | 3.0356 | 87.48 | -0.33% | 7.45x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | RE/USD ⭐ | 0.22197 | 86.48 | +0.39% | 7.21x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | XDG/USD | 0.0587102 | 84.19 | -0.17% | 6.20x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 71.56 | 69.99 | -0.33% | 5.23x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | DOT/USD | 0.6509 | 68.61 | -0.38% | 14.52x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 8 | AAVE/USD | 94.45 | 67.73 | -0.57% | 2.32x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | AVAX/USD | 6.499 | 66.22 | -0.35% | 10.12x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | SPACE/USD | 0.006061 | 65.21 | -0.67% | 0.57x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 11 | SKY/USD | 0.04984 | 63.79 | -0.83% | 0.10x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 12 | HYPE/USD | 66.24 | 58.37 | -0.63% | 1.42x | MODERATE 49/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.40122 | 89.33 | +2.94% | 4.28x | 6095 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | RE/USD ⭐ | 0.22202 | 81.84 | +0.39% | 7.21x | 5497 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 3 | USELESS/USD | 0.08128 | 81.09 | +0.58% | 3.25x | 2384 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** DRV/USD, RE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
