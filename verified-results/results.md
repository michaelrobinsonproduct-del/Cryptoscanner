# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T20:36:59.423963+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52004364963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7421cd4f6de4eac4499344e989502b619e1605bf (atomic ledger/results publication)
**Ledger generation:** 5506 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 187.5 | 98.534 | 96.186 | +7.93% | +1.19% | 0.64x | 7.6 | 2026-12-26T20:36:54.596106+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.5073 | 59.553 | 42.482 | +0.81% | +0.41% | 4.84x | 3.6 | 2026-12-26T20:36:54.596106+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.09005 | 54.324 | 46.287 | +1.51% | -0.56% | 2.09x | 2.2 | 2026-12-26T20:36:54.596106+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00897 | 44.620 | 50.135 | +4.30% | -0.22% | 0.56x | 22.3 | 2026-12-26T20:36:54.596106+00:00 | Not calibrated | WEAK 17/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03812 | 42.335 | 38.882 | +0.85% | +0.08% | 1.31x | 5.3 | 2026-12-26T20:36:54.596106+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.186 | 187.5 | +1.19% | 0.64x |
| 2 | FUN/USD | 50.135 | 0.00897 | -0.22% | 0.56x |
| 3 | CC/USD | 46.287 | 0.09005 | -0.56% | 2.09x |
| 4 | UNI/USD | 42.482 | 4.5073 | +0.41% | 4.84x |
| 5 | NIGHT/USD | 38.882 | 0.03812 | +0.08% | 1.31x |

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

- Persisted scans: 5506; predictions: 53255; observations: 3324926.
- Matured sampled outcomes across 1/6/24/48h: 160822; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52004364963 · **Generation:** 5506 · **Legacy run:** 52004364963
**Main quote time:** 2026-12-26T20:36:59.423963+00:00 · **Legacy report time:** 2026-12-26T20:37:30.684552+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 187.5 | 98.53 | +1.19% | 0.64x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD ⭐ | 4.5073 | 59.55 | +0.41% | 4.84x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09005 | 54.32 | -0.56% | 2.09x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | FUN/USD | 0.00897 | 44.62 | -0.22% | 0.56x | WEAK 17/100 | EXTREME 100/100 | Do nothing |
| 5 | NIGHT/USD ⭐ | 0.03812 | 42.33 | +0.08% | 1.31x | MODERATE 66/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.5073 | 59.82 | +0.41% | 4.84x | 3600 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03814 | 42.10 | +0.08% | 1.31x | 12682 | MODERATE 66/100 | HIGH 60/100 | Watch |

**Same-run overlap:** UNI/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
