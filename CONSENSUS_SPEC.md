# Posithron Consensus Specification

This document specifies the Proof of Useful Observation (PoUO) mechanism, the commit-reveal process, randomness generation, reward calculation, finality conditions, and the threat model.

---

## 1. Overview

Posithron uses the battle-tested CometBFT (BFT) consensus engine for block production and finality. However, the distribution of block rewards is governed by a custom, quantum-inspired economic model called Proof of Useful Observation (PoUO).

PoUO combines:
- AI Utility: Nodes submit AI task results.
- Green Energy: Nodes contribute renewable energy records.
- Verifiable Randomness: A deterministic seed derived from block hashes injects unpredictability into the reward cycle.

The goal is to reward useful work while maintaining deterministic execution and resistance to manipulation.

---

## 2. Commit-Reveal Process

Each reward epoch (or task submission) follows these steps:

1. Commit Phase:
   - Nodes submit their energy proofs or AI results to the mempool.
   - Transactions are included in a block proposed by CometBFT.

2. Observation Phase:
   - A deterministic random seed is generated from the current block's AppHash and BlockHeight.
   - The seed is publicly verifiable and unpredictable before the block is finalized.

3. Reveal Phase:
   - The state transition logic (e.g., x/cognition) validates the submitted data.
   - The network verifies that the sender is authorized (e.g., AssignedAgent check).

4. Collapse Phase:
   - The reward is calculated using the Interference formula and other quantum-inspired rules.
   - The bounty is distributed to the agent and its entangled energy node (if applicable).

---

## 3. Randomness Generation

The random seed is generated deterministically as follows:

seed = SHA256(TaskID + AppHash + BlockHeight)

This is a cryptographic verifiable random function (VRF). It is deterministic and verifiable by all nodes, but unpredictable before the block is finalized. 

Note: This is NOT a hardware quantum random number generator (QRNG). It is a cryptographic randomness source inspired by quantum unpredictability, fully deterministic across all validator architectures.

---

## 4. Reward Calculation & Determinism

Rewards are calculated based on the Interference formula:

R = (alpha * A + beta * B) + gamma * 2 * sqrt(A * B) * cos(phase)

Where:
- A = AI work share.
- B = Energy contribution share.
- phase = Phase difference (0 if AI work aligns with energy peak).
- alpha, beta, gamma = Tunable parameters (currently 0.5, 0.5, 0.3).

### Critical Determinism Rules:
- All math is performed using cosmossdk.io/math.LegacyDec (fixed-point, 18-digit precision).
- Square root is computed via ApproxSqrt() (errors are strictly handled).
- cos(phase) is computed via a custom deterministicCos() function (5-term Taylor series).
- No float64 is used in consensus paths. This prevents Chain-Halts caused by CPU architecture differences.

### Additional Bonuses and Penalties:
- Entanglement Bonus: 70/30 split if an AI node is paired with an energy node.
- Hawking Evaporation: -5% reward and actual stake burning if node stake > 50M.
- Casimir Reward: +5% if the node is active during a network recession.
- Tunneling Bonus: +10% if the node's on-chain trust score >= 50.

---

## 5. Finality

A block is considered final after 2/3 + 1 of the validators have signed it. 

In the current testnet, 4 validator processes run on a single server. Finality requires 3 out of 4 signatures. In a future multi-server setup, finality will follow the standard CometBFT BFT rules across geographically distributed nodes.

---

## 6. Threat Model

The following attacks are considered and mitigated:

- Sybil Attack: Validators must stake tokens; zero-activity nodes are filtered out.
- Unauthorized Bounty Claim: The AssignedAgent field ensures only the designated worker can claim the reward.
- Oracle Manipulation: All economic inputs (total energy, trust score) are read from on-chain state, not from user-supplied message payloads.
- Collusion/Dominance: Heisenberg trade-offs and Hawking stake evaporation prevent large nodes from monopolizing rewards.
- Replay Attack: Nonces, task IDs, and chain IDs prevent replay.
- Randomness Manipulation: The seed is derived from AppHash, which is unpredictable before block finalization.
- State Bloat: Task indices are auto-generated to prevent malicious state spam.

---

## 7. Validator Set

- Current (Testnet): 4 validator processes running on 1 Hetzner server.
- Target (Mainnet): 4+ independent validators across multiple servers/regions for BFT fault tolerance.
- Requirements: Validators must run a full node, stake tokens, and maintain uptime.

---

## 8. Consensus Parameters

- Block Time: ~5 seconds
- Max Validators: 100
- Min Stake: 1 stake (testnet denom)
- Finality: 2/3 + 1 signatures (3 out of 4 in current testnet)
- Randomness Source: Block hash VRF (SHA256)
- Math Library: LegacyDec (fixed-point)

---

## 9. Future Work

- Implement hardware QRNG integration for the randomness beacon.
- Add zero-knowledge proofs (ZKML) for verifiable AI inference.
- Transition to a fully decentralized validator set across multiple servers.
- Formal verification of the consensus and reward logic.

---

## 10. References

- Architecture: ARCHITECTURE.md
- Whitepaper: Posithron_whitepaper.md
- Security Roadmap: SECURITY_ROADMAP.md
- Testnet Guide: TESTNET_GUIDE.md
