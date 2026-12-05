# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T02:10:15.749607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47465315039
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9d3601f098c480592b173f648ef0ffed1366d41d (atomic ledger/results publication)
**Ledger generation:** 3069 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0351 | 91.886 | 84.322 | +9.38% | +2.85% | 0.33x | 31.4 | 2026-12-05T02:10:13.742466+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | EUL/USD | 0.7405 | 55.331 | 54.852 | +11.20% | +1.30% | 0.40x | 45.0 | 2026-12-05T02:10:13.742466+00:00 | Not calibrated | WEAK 43/100 | EXTREME 97/100 | Do nothing | WATCH |
| 3 | CT/USD | 0.1269 | 48.573 | 31.316 | +2.26% | +2.01% | 1.72x | 31.6 | 2026-12-05T02:10:13.742466+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ASTER/USD | 0.34805 | 39.776 | 41.710 | +2.23% | +0.63% | 0.49x | 23.6 | 2026-12-05T02:10:13.742466+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04044 | 28.700 | 30.722 | +1.10% | +0.92% | 0.34x | 22.3 | 2026-12-05T02:10:13.742466+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 84.322 | 0.0351 | +2.85% | 0.33x |
| 2 | EUL/USD | 54.852 | 0.7405 | +1.30% | 0.40x |
| 3 | ASTER/USD | 41.710 | 0.34805 | +0.63% | 0.49x |
| 4 | CT/USD | 31.316 | 0.1269 | +2.01% | 1.72x |
| 5 | SKY/USD | 30.722 | 0.04044 | +0.92% | 0.34x |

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

- Persisted scans: 3069; predictions: 27843; observations: 1861281.
- Matured sampled outcomes across 1/6/24/48h: 77094; gap abstentions: 30773. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47465315039 · **Generation:** 3069 · **Legacy run:** 47465315039
**Main quote time:** 2026-12-05T02:10:15.749607+00:00 · **Legacy report time:** 2026-12-05T02:10:48.098974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0351 | 91.89 | +2.85% | 0.33x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 2 | EUL/USD | 0.7405 | 55.33 | +1.30% | 0.40x | WEAK 43/100 | EXTREME 97/100 | Do nothing |
| 3 | CT/USD ⭐ | 0.1269 | 48.57 | +2.01% | 1.72x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | ASTER/USD | 0.34805 | 39.78 | +0.63% | 0.49x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 5 | SKY/USD | 0.04044 | 28.70 | +0.92% | 0.34x | WEAK 34/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1269 | 58.79 | +2.01% | 1.72x | 2776 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 2 | TON/USD | 0.688 | 36.32 | +1.18% | 1.79x | 6843 | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | DOS/USD | 0.0473 | 26.61 | +2.16% | 1.33x | 1905 | WEAK 43/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
