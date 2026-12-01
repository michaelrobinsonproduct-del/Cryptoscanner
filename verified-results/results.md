# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T11:17:24.659134+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46634513018
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a1ff1a1e79d51c6dfed9c2902cb7340b79169848 (atomic ledger/results publication)
**Ledger generation:** 2579 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.029 | 95.803 | 96.541 | +6.79% | +0.53% | 0.66x | 6.9 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.08907 | 93.744 | 74.509 | +6.70% | +0.85% | 3.27x | 15.7 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | AERO/USD | 0.4098 | 89.143 | 74.387 | +6.17% | -0.05% | 9.37x | 2.4 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 4 | QNT/USD | 146.69 | 87.502 | 73.010 | +4.82% | +0.49% | 2.20x | 4.1 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 3.2788 | 86.956 | 84.849 | +4.50% | +0.03% | 1.19x | 3.4 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SKY/USD | 0.05411 | 86.650 | 76.438 | +8.59% | +0.67% | 1.68x | 11.1 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | TRUMP/USD | 0.7909 | 79.622 | 77.334 | +6.06% | +0.08% | 1.19x | 6.3 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 73.64 | 77.591 | 65.426 | +1.59% | -0.05% | 2.24x | 1.4 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 70.37 | 75.952 | 78.297 | +3.53% | +0.52% | 0.51x | 2.8 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 61275.8 | 75.729 | 75.424 | +2.92% | +0.00% | 1.03x | 0.0 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ETH/USD | 1712.16 | 72.800 | 74.842 | +2.93% | +0.00% | 0.79x | 1.3 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.125589 | 68.636 | 63.279 | +1.19% | -0.00% | 1.54x | 0.1 | 2026-12-01T11:17:18.181857+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.541 | 26.029 | +0.53% | 0.66x |
| 2 | NEAR/USD | 84.849 | 3.2788 | +0.03% | 1.19x |
| 3 | HYPE/USD | 78.297 | 70.37 | +0.52% | 0.51x |
| 4 | TRUMP/USD | 77.334 | 0.7909 | +0.08% | 1.19x |
| 5 | SKY/USD | 76.438 | 0.05411 | +0.67% | 1.68x |
| 6 | XBT/USD | 75.424 | 61275.8 | +0.00% | 1.03x |
| 7 | ETH/USD | 74.842 | 1712.16 | +0.00% | 0.79x |
| 8 | USELESS/USD | 74.509 | 0.08907 | +0.85% | 3.27x |
| 9 | AERO/USD | 74.387 | 0.4098 | -0.05% | 9.37x |
| 10 | QNT/USD | 73.010 | 146.69 | +0.49% | 2.20x |
| 11 | SOL/USD | 65.426 | 73.64 | -0.05% | 2.24x |
| 12 | XLM/USD | 63.279 | 0.125589 | -0.00% | 1.54x |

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

- Persisted scans: 2579; predictions: 23144; observations: 1563134.
- Matured sampled outcomes across 1/6/24/48h: 61217; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46634513018 · **Generation:** 2579 · **Legacy run:** 46634513018
**Main quote time:** 2026-12-01T11:17:24.659134+00:00 · **Legacy report time:** 2026-12-01T11:18:33.469320+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.029 | 95.80 | +0.53% | 0.66x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.08907 | 93.74 | +0.85% | 3.27x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | AERO/USD | 0.4098 | 89.14 | -0.05% | 9.37x | STRONG 75/100 | HIGH 66/100 | Watch |
| 4 | QNT/USD ⭐ | 146.69 | 87.50 | +0.49% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD | 3.2788 | 86.96 | +0.03% | 1.19x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | SKY/USD ⭐ | 0.05411 | 86.65 | +0.67% | 1.68x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 7 | TRUMP/USD ⭐ | 0.7909 | 79.62 | +0.08% | 1.19x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 73.64 | 77.59 | -0.05% | 2.24x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 70.37 | 75.95 | +0.52% | 0.51x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 61275.8 | 75.73 | +0.00% | 1.03x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | ETH/USD | 1712.16 | 72.80 | +0.00% | 0.79x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.125589 | 68.64 | -0.00% | 1.54x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 146.9 | 89.94 | +0.49% | 2.20x | 5930 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.08939 | 84.98 | +0.85% | 3.27x | 3713 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.151718 | 80.48 | +0.07% | 1.45x | 8373 | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD ⭐ | 0.05425 | 78.96 | +0.67% | 1.68x | 6522 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.7929 | 78.23 | +0.08% | 1.19x | 6683 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** USELESS/USD, QNT/USD, SKY/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
