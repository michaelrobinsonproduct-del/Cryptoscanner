# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:32:50.006032+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46861703285
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ae32d5c9a91d8c8f4f8635549d341c72af34065e (atomic ledger/results publication)
**Ledger generation:** 2716 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00938 | 94.157 | 76.859 | +8.82% | +0.96% | 2.25x | 21.3 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | FIGHT/USD | 0.02784 | 76.652 | 80.339 | +11.32% | -1.30% | 1.28x | 32.4 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | XDG/USD | 0.058923 | 53.509 | 54.535 | +0.41% | +0.14% | 0.83x | 1.1 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 4 | QNT/USD | 148.02 | 52.934 | 59.206 | +3.22% | -0.26% | 0.50x | 4.0 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.293128 | 49.963 | 50.615 | +1.68% | +0.08% | 0.89x | 0.8 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025949 | 47.451 | 35.627 | +1.19% | +0.79% | 1.79x | 7.3 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TON/USD | 0.975 | 43.060 | 27.546 | +0.52% | +0.10% | 2.65x | 20.5 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XAUT/USD | 3621.9 | 38.324 | 39.046 | +0.91% | +0.11% | 0.87x | 0.3 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SUSHI/USD | 0.1507 | 30.592 | 43.012 | +2.66% | -1.18% | 0.35x | 13.3 | 2026-12-02T10:32:41.841793+00:00 | Not calibrated | WEAK 15/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 80.339 | 0.02784 | -1.30% | 1.28x |
| 2 | MON/USD | 76.859 | 0.00938 | +0.96% | 2.25x |
| 3 | QNT/USD | 59.206 | 148.02 | -0.26% | 0.50x |
| 4 | XDG/USD | 54.535 | 0.058923 | +0.14% | 0.83x |
| 5 | TRX/USD | 50.615 | 0.293128 | +0.08% | 0.89x |
| 6 | SUSHI/USD | 43.012 | 0.1507 | -1.18% | 0.35x |
| 7 | XAUT/USD | 39.046 | 3621.9 | +0.11% | 0.87x |
| 8 | SENT/USD | 35.627 | 0.025949 | +0.79% | 1.79x |
| 9 | TON/USD | 27.546 | 0.975 | +0.10% | 2.65x |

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

- Persisted scans: 2716; predictions: 24671; observations: 1646812.
- Matured sampled outcomes across 1/6/24/48h: 67357; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 300 (sampled only; not a success-rate estimate).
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

**Writer:** 46861703285 · **Generation:** 2716 · **Legacy run:** 46861703285
**Main quote time:** 2026-12-02T10:32:50.006032+00:00 · **Legacy report time:** 2026-12-02T10:33:45.204441+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00938 | 94.16 | +0.96% | 2.25x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02784 | 76.65 | -1.30% | 1.28x | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | XDG/USD | 0.058923 | 53.51 | +0.14% | 0.83x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 4 | QNT/USD | 148.02 | 52.93 | -0.26% | 0.50x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TRX/USD | 0.293128 | 49.96 | +0.08% | 0.89x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 6 | SENT/USD | 0.025949 | 47.45 | +0.79% | 1.79x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 7 | TON/USD | 0.975 | 43.06 | +0.10% | 2.65x | MODERATE 57/100 | VERY_HIGH 72/100 | Watch |
| 8 | XAUT/USD | 3621.9 | 38.32 | +0.11% | 0.87x | WEAK 39/100 | HIGH 67/100 | Watch |
| 9 | SUSHI/USD | 0.1507 | 30.59 | -1.18% | 0.35x | WEAK 15/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00936 | 85.38 | +0.96% | 2.25x | 11244 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
