# Posithron Architecture

This document describes the high-level architecture of the Posithron blockchain, including core layers, custom modules, data flow, and the design principles that govern the system.

---

## 1. Overview

Posithron is a Cosmos SDK-based blockchain written in Go. It uses the battle-tested CometBFT engine for consensus (block production) and delegates the distribution of block rewards to a custom, quantum-inspired economic model called Proof of Useful Observation (PoUO).

The network is composed of:
- Cosmos SDK Core (bank, staking, auth, governance, distribution, etc.).
- 11 Custom Modules for energy tracking, AI task verification, reward calculation, and anti-centralization.
- CometBFT RPC for external access.
- A web dashboard for monitoring (GitHub Pages + RPC).
- A single Hetzner server running 4 validator processes (testnet phase).

---

## 2. High-Level Layers

Application Layer (REST / RPC / CLI / Dashboard)
        |
        v
Custom Modules (x/cognition, x/greenenergy, x/interference, ...)
        |
        v
Cosmos SDK Core (bank, staking, auth, gov, distribution)
        |
        v
CometBFT (BFT Consensus Engine)
        |
        v
P2P Network (libp2p, Gossip)
        |
        v
Storage (IAVL + LevelDB)

---

## 3. Custom Modules (11 Modules)

All custom modules reside in the x/ directory and are wired into the application via depinject.

| Module | Path | Responsibility |
|---|---|---|
| Posithron | x/posithron | Foundational module and chain-level parameters. |
| Cognition | x/cognition | Manages task creation, result submission, and bounty payouts. Includes AssignedAgent access control. |
| GreenEnergy | x/greenenergy | Records and verifies renewable energy production (kWh) on-chain. |
| Interference | x/interference | Calculates the core interference reward formula using deterministic math. |
| QRNG | x/qrng | Provides verifiable randomness derived from block hashes (quantum-inspired). |
| Entanglement | x/entanglement | Pairs AI nodes with Energy nodes to share rewards (70/30 split). |
| Hawking | x/hawking | Implements anti-centralization (stake evaporation and burning) for oversized nodes. |
| Casimir | x/casimir | Provides a baseline reward during network recessions. |
| Heisenberg | x/heisenberg | Enforces a trade-off between AI and energy contributions (prevents dominance). |
| Tunneling | x/tunneling | Manages trust scores and grants bonuses to highly reputable nodes. |
| AIWork | x/aiwork | Legacy module for AI compute tracking (Phase 1, deprecated in Phase 2). |

---

## 4. Consensus vs. Reward Distribution (Important Distinction)

- Consensus: CometBFT is used for block production, finality, and BFT safety.
- Reward Distribution: The PoUO model calculates how block rewards are split among participants based on their AI and energy contributions.

### PoUO Reward Flow:
1. Commit Phase: Nodes submit their energy proofs and AI task results to the mempool.
2. Observation Phase: A deterministic random seed (from AppHash + BlockHeight) is generated.
3. Collapse Phase: The winning block is selected by CometBFT (BFT).
4. Reward Phase: The Interference formula and related modules (Casimir, Hawking, Tunneling, Entanglement) compute the final reward and execute transfers.

---

## 5. Interference Reward Formula

The core economic formula is:

R = (alpha * A + beta * B) + gamma * 2 * sqrt(A * B) * cos(phase)

Where:
- A = Normalized AI work share.
- B = Normalized energy contribution share.
- phase = Phase difference (0 if AI work aligns with energy peak).
- alpha, beta, gamma = Tunable parameters (currently 0.5, 0.5, 0.3), stored in Params and governed by x/gov.

### Implementation Details:
- All arithmetic is performed using cosmossdk.io/math.LegacyDec (fixed-point, 18-digit precision).
- Square root is calculated via ApproxSqrt().
- cos(phase) is calculated via a custom deterministicCos() (5-term Taylor series), ensuring bit-for-bit identical results across all CPU architectures.
- No float64 is used in state transitions. This prevents Chain-Halts caused by non-determinism.

---

## 6. Data Flow: Submitting an AI Result

A typical transaction flows through:

1. Client: Sends MsgSubmitResult via CLI / RPC.
2. Mempool: Transaction is validated and broadcast.
3. CometBFT: Proposes a block.
4. x/cognition:
   - Validates AssignedAgent (only the assigned agent can submit).
   - Parses ai_quality and rejects negative/NaN values.
   - Walks x/greenenergy to sum the agent's total energy (rejects negative totals).
5. x/interference: Computes the interference reward using LegacyDec and deterministicCos.
6. x/hawking, x/casimir, x/tunneling: Apply bonuses/penalties (stake evaporation, baseline reward, trust bonus).
7. x/entanglement: Splits the bounty (70/30) if an energy node is paired.
8. x/bank: Transfers the bounty to the agent and energy node.
9. Block is finalized.

---

## 7. Security Principles

- Deterministic State Transitions: All consensus-critical math is deterministic (no float64).
- Zero Trust in User Input: All economic values (stake, trust score, energy amount) are read from on-chain state, not from message payloads.
- Access Control: SubmitResult (AssignedAgent), EvaporateStake (owner), UpdateParams (gov authority), UpdateTaskRecord (owner) are all strictly guarded.
- State Integrity: CreateTaskRecord auto-generates indices to prevent state bloat.
- Error Propagation: All Walk errors abort the transaction (no silent failures).
- Infrastructure: UFW firewall, key-based SSH, Cloudflare Tunnel for HTTPS RPC.

For a full threat model, see SECURITY_ROADMAP.md.

---

## 8. Technology Stack

| Layer | Technology |
|---|---|
| Language | Go 1.26+ |
| Framework | Cosmos SDK v0.55.0 |
| Consensus | CometBFT v0.40.0 |
| Storage | IAVL + LevelDB |
| RPC | CometBFT RPC |
| Dashboard | HTML/CSS/JS (GitHub Pages) |
| Tunnel | Cloudflare Tunnel (HTTPS) |
| Server | Hetzner (Ubuntu 22.04) |
| Network Status | 4 Validator Processes, 1 Server (Testnet) |

---

## 9. Future Roadmap (Architecture)

- Multi-Server Deployment: Distribute the 4 validators across independent servers/regions.
- Module Deprecation: Safely remove or neutralize x/aiwork and legacy x/entanglement logic (Phase 2).
- Oracle Integration: Add a manipulation-resistant price oracle for discount-based valuation.
- SDK & Explorer: Release client SDKs and a public block explorer.

For full security and business roadmap, see SECURITY_ROADMAP.md and SALES_SUMMARY.md.

---

## 10. References

- GitHub: https://github.com/manourbakhsh-cyber/Posithron
- Whitepaper: Posithron_whitepaper.md
- Testnet Guide: TESTNET_GUIDE.md
- Security Roadmap: SECURITY_ROADMAP.md
