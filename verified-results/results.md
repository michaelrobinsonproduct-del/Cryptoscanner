# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T07:07:17.093323+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46595427163
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 18dc04d27447a0dae0e28b51962d1dfcf7a29835 (atomic ledger/results publication)
**Ledger generation:** 2554 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2639 | 97.850 | 81.668 | +4.03% | +0.24% | 11.82x | 3.1 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 26.206 | 97.284 | 96.761 | +7.51% | +1.21% | 0.45x | 6.5 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1695.65 | 83.980 | 68.508 | +1.93% | +0.09% | 2.92x | 0.1 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.781 | 83.910 | 66.409 | +4.73% | +0.50% | 4.44x | 7.7 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 144.91 | 80.436 | 63.217 | +3.54% | +0.44% | 2.82x | 5.5 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 9.32464 | 78.471 | 62.732 | +1.36% | +0.15% | 18.47x | 3.5 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002895 | 67.657 | 69.275 | +3.28% | -0.07% | 0.87x | 6.9 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.08919 | 67.150 | 73.269 | +6.84% | -0.09% | 0.43x | 16.8 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XBT/USD | 60469.1 | 67.134 | 65.939 | +1.56% | +0.11% | 1.06x | 0.0 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 561.53 | 62.392 | 46.090 | +1.41% | +0.26% | 16.75x | 1.2 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 68.84 | 61.904 | 62.507 | +1.28% | +0.09% | 0.90x | 2.9 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.1506 | 61.749 | 66.458 | +2.33% | +0.28% | 0.39x | 2.7 | 2026-12-01T07:07:08.852485+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.761 | 26.206 | +1.21% | 0.45x |
| 2 | NEAR/USD | 81.668 | 3.2639 | +0.24% | 11.82x |
| 3 | USELESS/USD | 73.269 | 0.08919 | -0.09% | 0.43x |
| 4 | PUMP/USD | 69.275 | 0.002895 | -0.07% | 0.87x |
| 5 | ETH/USD | 68.508 | 1695.65 | +0.09% | 2.92x |
| 6 | ADA/USD | 66.458 | 0.1506 | +0.28% | 0.39x |
| 7 | TRUMP/USD | 66.409 | 0.781 | +0.50% | 4.44x |
| 8 | XBT/USD | 65.939 | 60469.1 | +0.11% | 1.06x |
| 9 | QNT/USD | 63.217 | 144.91 | +0.44% | 2.82x |
| 10 | LINK/USD | 62.732 | 9.32464 | +0.15% | 18.47x |
| 11 | HYPE/USD | 62.507 | 68.84 | +0.09% | 0.90x |
| 12 | BNB/USD | 46.090 | 561.53 | +0.26% | 16.75x |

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

- Persisted scans: 2554; predictions: 22844; observations: 1547885.
- Matured sampled outcomes across 1/6/24/48h: 60261; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46595427163 · **Generation:** 2554 · **Legacy run:** 46595427163
**Main quote time:** 2026-12-01T07:07:17.093323+00:00 · **Legacy report time:** 2026-12-01T07:08:25.985655+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2639 | 97.85 | +0.24% | 11.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 26.206 | 97.28 | +1.21% | 0.45x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD ⭐ | 1695.65 | 83.98 | +0.09% | 2.92x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.781 | 83.91 | +0.50% | 4.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 144.91 | 80.44 | +0.44% | 2.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 9.32464 | 78.47 | +0.15% | 18.47x | STRONG 94/100 | HIGH 55/100 | Watch |
| 7 | PUMP/USD | 0.002895 | 67.66 | -0.07% | 0.87x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | USELESS/USD | 0.08919 | 67.15 | -0.09% | 0.43x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XBT/USD ⭐ | 60469.1 | 67.13 | +0.11% | 1.06x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD | 561.53 | 62.39 | +0.26% | 16.75x | STRONG 86/100 | HIGH 55/100 | Watch |
| 11 | HYPE/USD | 68.84 | 61.90 | +0.09% | 0.90x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.1506 | 61.75 | +0.28% | 0.39x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.259 | 100.00 | +0.24% | 11.82x | 16817 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 144.91 | 85.17 | +0.44% | 2.82x | 6146 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7802 | 83.77 | +0.50% | 4.44x | 5907 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1694.73 | 82.40 | +0.09% | 2.92x | 48734 | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD ⭐ | 9.32598 | 73.30 | +0.15% | 18.47x | 5857 | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 60434.3 | 70.62 | +0.11% | 1.06x | 172144 | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | SKY/USD | 0.0514 | 70.13 | +0.25% | 2.40x | 6792 | STRONG 90/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, ETH/USD, TRUMP/USD, QNT/USD, LINK/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
