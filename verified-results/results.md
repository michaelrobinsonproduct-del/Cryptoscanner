# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T23:11:24.993730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52021662444
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e13451b0c89d0d73979d211603adc433b0510173 (atomic ledger/results publication)
**Ledger generation:** 5517 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 186.9712 | 97.155 | 95.109 | +7.62% | +0.15% | 1.13x | 9.8 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CC/USD | 0.09062 | 57.812 | 51.169 | +2.15% | +0.73% | 1.30x | 1.1 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 3 | CAP/USD | 0.108176 | 57.353 | 58.071 | +3.24% | +0.02% | 0.92x | 0.1 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 4 | UNI/USD | 4.5301 | 53.494 | 45.031 | +1.32% | +0.24% | 1.73x | 5.1 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00886 | 48.496 | 46.797 | +3.02% | +0.11% | 1.11x | 11.3 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0382 | 42.689 | 42.061 | +1.06% | +0.16% | 0.98x | 2.6 | 2026-12-26T23:11:20.084322+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.109 | 186.9712 | +0.15% | 1.13x |
| 2 | CAP/USD | 58.071 | 0.108176 | +0.02% | 0.92x |
| 3 | CC/USD | 51.169 | 0.09062 | +0.73% | 1.30x |
| 4 | FUN/USD | 46.797 | 0.00886 | +0.11% | 1.11x |
| 5 | UNI/USD | 45.031 | 4.5301 | +0.24% | 1.73x |
| 6 | NIGHT/USD | 42.061 | 0.0382 | +0.16% | 0.98x |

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

- Persisted scans: 5517; predictions: 53318; observations: 3331567.
- Matured sampled outcomes across 1/6/24/48h: 161237; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52021662444 · **Generation:** 5517 · **Legacy run:** 52021662444
**Main quote time:** 2026-12-26T23:11:24.993730+00:00 · **Legacy report time:** 2026-12-26T23:11:57.715416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 186.9712 | 97.15 | +0.15% | 1.13x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | CC/USD ⭐ | 0.09062 | 57.81 | +0.73% | 1.30x | STRONG 74/100 | HIGH 60/100 | Watch |
| 3 | CAP/USD | 0.108176 | 57.35 | +0.02% | 0.92x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 4 | UNI/USD ⭐ | 4.5301 | 53.49 | +0.24% | 1.73x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | FUN/USD ⭐ | 0.00886 | 48.50 | +0.11% | 1.11x | MODERATE 54/100 | VERY_HIGH 80/100 | Watch |
| 6 | NIGHT/USD | 0.0382 | 42.69 | +0.16% | 0.98x | WEAK 41/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 186.2515 | 85.97 | +0.15% | 1.13x | 16932 | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | CC/USD ⭐ | 0.09065 | 68.41 | +0.73% | 1.30x | 8291 | STRONG 79/100 | HIGH 60/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00886 | 57.82 | +0.11% | 1.11x | 2397 | MODERATE 54/100 | EXTREME 86/100 | Do nothing |
| 4 | UNI/USD ⭐ | 4.5286 | 50.49 | +0.24% | 1.73x | 3547 | STRONG 80/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, CC/USD, UNI/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
