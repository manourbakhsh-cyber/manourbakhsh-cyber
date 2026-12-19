# ⚛️ Posithron Protocol

---

<p align="center">
  <img src="Posithron_logo.png" alt="Posithron Logo" width="300"/>
</p>

🌐 **[Pioneering Testnet Dashboard](http://2.31.176.251)** · 🧪 **[Testnet Guide](TESTNET_GUIDE.md)** · 📄 **[Whitepaper](Posithron_whitepaper.md)** · 📊 **[Pitch Deck](PITCH_DECK.md)** · 🏗️ **[Architecture](ARCHITECTURE.md)** · ⚙️ **[Consensus Spec](CONSENSUS_SPEC.md)** · 🔐 **[Security Roadmap](SECURITY_ROADMAP.md)** · 💼 **[Sales Summary](SALES_SUMMARY.md)**

![Posithron Live Dashboard](dashboard-live.png)

### Beyond Energy-Wasting Proof-of-Work
  **Where Intelligence Meets Energy**


---

## Connecting Useful AI Computation with Renewable Energy

Posithron is a modular Layer-1 blockchain project built on **Cosmos SDK v0.55** and powered by **CometBFT Byzantine Fault Tolerant (BFT) consensus**.

Its vision is to connect useful artificial intelligence computation with renewable energy participation through a programmable, application-level economic framework.

Rather than treating computation and energy as isolated resources, Posithron explores a model in which both contribution streams can participate in a shared economic architecture.

The **Pioneering Live Testnet** has produced more than **502,000 blocks** and represents an earlier generation of the project. Separately, the updated acquisition source has demonstrated block production, block finalization, and application state commitment in a controlled development environment.

---

## 1. Project Overview

Posithron brings together three principal concepts:

- **AI Utility:** Recording and evaluating AI-related computational work.
- **Renewable Energy:** Representing energy contributions through on-chain application records.
- **Interference-Based Economics:** Connecting AI-related and energy-related contribution values through a mathematical economic model.

The project's economic framework is called **Proof of Useful Observation (PoUO)**.

PoUO is an application-level economic concept. It does not replace CometBFT or independently determine blockchain consensus.

Posithron's quantum-inspired terminology describes mathematical and economic design concepts. It does not imply quantum-computing hardware or quantum-secured blockchain consensus.

---

## 2. Blockchain Architecture

Posithron combines three architectural layers:

| Component | Responsibility |
|---|---|
| CometBFT | Block proposal, validator coordination, consensus, and block finality |
| Cosmos SDK Application | Transaction processing, module execution, and application-state management |
| Posithron Economic Layer | Contribution evaluation, economic-score calculation, and application-level payment logic |

This separation is fundamental to the design: **CometBFT handles blockchain consensus; Posithron's application modules handle project-specific economic operations.**

For the detailed system structure, see [ARCHITECTURE.md](ARCHITECTURE.md).

---

## 3. Interference-Based Economic Model

The project's conceptual economic expression is:

\[
R = (\alpha A + \beta B) + \gamma \cdot 2\sqrt{AB}\cos(\phi)
\]

Where:

| Symbol | Meaning |
|---|---|
| \(A\) | AI-related contribution input |
| \(B\) | Renewable-energy-related contribution input |
| \(\alpha\) | AI contribution weighting parameter |
| \(\beta\) | Energy contribution weighting parameter |
| \(\gamma\) | Interference coefficient |
| \(\phi\) | Phase parameter used in the interaction term |
| \(R\) | Calculated economic score |

In the updated `SubmitResult` implementation, the effective contribution values are processed before the base and interference components are calculated.

The documented sequence is:

1. **Heisenberg Cross-Dampening:** Conditional reductions are applied to effective contribution values based on the configured threshold rules.
2. **Lambda Floor:** A minimum effective-energy value is applied.
3. **Phase Derivation:** A deterministic hash-based phase input is derived from task and block-related data.
4. **Economic Score Calculation:** The base and interference components are calculated using the resulting effective values.
5. **Score Adjustments:** The applicable Tunneling, Hawking, and conditional Casimir adjustments are applied.

The updated acquisition source uses `cosmossdk.io/math.LegacyDec`, `ApproxSqrt()` with error handling, and a custom `deterministicCos()` implementation based on a five-term Taylor-series approximation in the identified economic calculation path.

Further cross-architecture testing remains part of the security roadmap.

### Economic Score Is Not the Task Payment

An important distinction in the current implementation is the separation between `rewardInt` and `task.Bounty`.

| Value | Meaning |
|---|---|
| `rewardInt` | Calculated economic score recorded by the application |
| `task.Bounty` | Predefined task payment amount used by the bank-transfer operations |

The economic calculation produces `rewardInt`. The actual payment operation uses the task's predefined `task.Bounty`; it does not transfer `rewardInt`.

The independent `Interference.ComputeReward` path also maintains its own reward-calculation information and should not be confused with the `SubmitResult` task-payment workflow.

### Current Economic Input Limitations

The current implementation does not establish a shared normalization scale between AI quality and energy records.

It also does not enforce an upper limit of 100 for `AiQuality`, or define a physical measurement unit for `EnergyRecord.Amount`.

Accordingly, on-chain energy records should not be interpreted as independent verification of physical energy production.

These limitations are documented and remain subjects for future economic and technical development.

---

## 4. Economic Mechanisms

Posithron's economic architecture includes several complementary mechanisms.

### Entanglement — Conditional 70/30 Allocation

When the applicable Energy Node association condition is satisfied in the updated `SubmitResult` payment path, the predefined task bounty is allocated as follows:

- **70% of `task.Bounty` to the AI Agent.**
- **30% of `task.Bounty` to the associated Energy Node.**

**The 70/30 allocation applies to the transferable task bounty, not to `rewardInt`.**

### Heisenberg — Conditional Cross-Dampening

Heisenberg applies conditional reductions to effective AI-related or energy-related contribution values before the economic score is calculated.

It is a cross-dampening mechanism. It should not be interpreted as a mathematical guarantee that the two contribution streams will become balanced or equal.

### Tunneling — Trust-Related Score Adjustment

The updated result-processing path applies a 10% adjustment to the economic score under the documented Tunneling logic.

### Hawking — Score Adjustment and Stake Management

The updated result-processing path applies a 5% reduction to the economic score.

Hawking also includes separate stake-management functionality in the updated acquisition source. Its stake-burning operation is distinct from the economic-score adjustment.

### Casimir — Conditional 5% Score Adjustment

When the relevant `PresenceRecord` is in the `active` state, the updated result-processing path applies a 5% adjustment to the economic score.

Casimir is not a baseline payment, an independent token distribution, or a mechanism that measures network recession.

**These economic-score adjustments do not themselves increase or decrease the transferable `task.Bounty`.**

For the full execution sequence and implementation details, see [ARCHITECTURE.md](ARCHITECTURE.md) and [CONSENSUS_SPEC.md](CONSENSUS_SPEC.md).

---

## 5. Modular Architecture

Posithron uses a modular Cosmos SDK application structure with eleven custom modules.

| Module | Package | Primary Responsibility |
|---|---|---|
| Cognition | `x/cognition` | AI task management, result submission, and bounty workflows |
| GreenEnergy | `x/greenenergy` | Renewable energy contribution records |
| Interference | `x/interference` | Interference-related economic calculations |
| Entanglement | `x/entanglement` | Participant association and conditional reward allocation |
| Posithron | `x/posithron` | Foundational project-specific functionality and parameters |
| Hawking | `x/hawking` | Stake-management mechanisms |
| Heisenberg | `x/heisenberg` | Conditional contribution cross-dampening |
| Casimir | `x/casimir` | Conditional economic-score adjustment |
| Tunneling | `x/tunneling` | Trust and reputation-related functionality |
| QRNG | `x/qrng` | Quantum-inspired hash-based functionality |
| AIWork | `x/aiwork` | Legacy AI computation functionality |

**Module status:** `AIWork` is the only module currently classified as Legacy. `Cognition` and `Entanglement` are active core modules.

The planned deprecation or neutralization of `AIWork` is documented in the development roadmap.

---

## 6. Randomness and Deterministic Execution

The updated acquisition source documents a deterministic hash-based phase derivation using task and block-related inputs:

```text
Task ID
   +
Block AppHash
   +
Block Height
   |
   v
SHA-256 Hash
   |
   v
Bounded Phase Input
   |
   v
deterministicCos()
```

This is **Deterministic Hash-Based Derivation**, not a standard Verifiable Random Function (VRF) or an independent random beacon.

The documented phase derivation does not use renewable-energy production timestamps or solar-generation peaks.

Similarly, the `QRNG` module's name reflects the project's quantum-inspired terminology. It does not indicate the presence of a physical quantum random number generator or dedicated quantum hardware.

### Deterministic Economic Arithmetic

The updated acquisition source includes improvements in the identified economic calculation path through:

- `cosmossdk.io/math.LegacyDec`
- `ApproxSqrt()` with error handling
- A custom `deterministicCos()` implementation based on a five-term Taylor-series approximation

These improvements are intended to reduce the risk of floating-point-related validator divergence in the relevant calculation path.

They should not be interpreted as a claim that every floating-point operation throughout the entire codebase has been eliminated. Further repository-wide verification and cross-architecture testing remain necessary.

---

## 7. Testnet History and Updated Development Status

Posithron has an earlier public testnet history and a separately maintained updated acquisition source.

### Earlier Public Testnet

The Pioneering Public Testnet has produced more than **502,000 blocks**.

This historical operational record belongs to an earlier software generation.

Its deployment consisted of four validator processes running on a single server. It should not be interpreted as a geographically distributed validator network or as evidence of production-level decentralization.

The public testnet and its historical dashboard should not be treated as independent validation of every improvement in the updated acquisition source.

### Updated Acquisition Source

The updated acquisition source has separately been executed in a controlled development environment, demonstrating:

- Block production.
- Block finalization.
- Application state commitment.

The updated source has not been deployed as a replacement for the publicly accessible testnet.

The public testnet remains on the earlier software generation. This separation is a deliberate security and confidentiality decision; it does not indicate that the updated source is unbuilt or unexecuted.

---

## 8. Security Status and Development Roadmap

Security and deterministic execution are important design priorities for Posithron.

The updated acquisition source includes internal engineering improvements documented in [SECURITY_ROADMAP.md](SECURITY_ROADMAP.md).

### Implemented Improvements in the Updated Source

- Deterministic arithmetic improvements in the identified economic calculation path.
- Use of `LegacyDec` and a custom deterministic cosine approximation.
- Authorization checks in important state-mutating operations.
- Numeric input validation in relevant execution paths.
- Improved error propagation in relevant state-read operations.
- Alignment of Heisenberg-related economic logic across relevant execution paths.
- Separation of the updated acquisition source from the earlier public testnet deployment.

### Security Disclosures

- The updated source has demonstrated execution in a controlled development environment.
- The historical public testnet is based on an earlier software version.
- The updated acquisition source has not been deployed to the public testnet.
- The earlier public testnet infrastructure used four validator processes on a single server.
- No independent third-party security audit has been completed.
- No formal public bug bounty program has been established.
- The project is not represented as production-ready Mainnet software.
- Further economic simulation, adversarial testing, and cross-architecture validation remain necessary.

### Future Development Work

The documented roadmap includes:

- Distributed validator deployment.
- Broader module integration, invariant, and fuzz testing.
- Adversarial reward and authorization testing.
- Cross-architecture deterministic execution testing.
- Planned price-oracle architecture and manipulation-resistance design.
- Independent third-party security audit.
- Formal vulnerability disclosure and bug bounty processes.
- Mainnet infrastructure, governance, and operational hardening.

For the detailed threat model, implemented protections, known limitations, and development phases, see [SECURITY_ROADMAP.md](SECURITY_ROADMAP.md).

---

## 9. Tokenomics and Simulation Materials

The repository includes:

- [tokenomics.json](tokenomics.json) — Proposed tokenomics design.
- [simulation_v0.3.py](simulation_v0.3.py) — Economic simulation material.

The tokenomics file represents a proposed design. Its proposed supply, allocation, and vesting structure should not be interpreted as an already activated on-chain token supply cap, distribution system, or vesting mechanism.

These materials are provided as part of the project's development and evaluation resources.

---

## 10. Project Acquisition

**Posithron Protocol is available for acquisition.**

The project represents an opportunity to acquire an existing blockchain architecture, source-code asset, economic design, and technical documentation rather than begin the development process from zero.

It is intended as a strategic foundation for a blockchain, AI infrastructure, renewable-energy, or Web3 development team seeking to evaluate, integrate, and further develop the concept.

### Acquisition Materials

Subject to the agreed transaction and due-diligence process, the acquisition package includes:

- Project source code.
- Relevant repositories and development history.
- Modular blockchain architecture.
- Technical specifications and project documentation.
- Economic model and tokenomics materials.
- Testnet and deployment documentation.
- Project brand and visual assets.
- Technical handover support as agreed.

The project is offered in its current development state, with implemented components, documented limitations, and a defined technical roadmap.

It is not represented as an independently audited, production-ready turnkey Mainnet system.

For acquisition details and indicative pricing, see:

**[SALES_SUMMARY.md — Sales Summary and Indicative Valuation](SALES_SUMMARY.md)**

---

## 11. Project Documentation

| Document | Description |
|---|---|
| [Whitepaper](Posithron_whitepaper.md) | Project vision, economic concepts, and overall design |
| [Architecture](ARCHITECTURE.md) | Modular architecture, system layers, and application execution |
| [Consensus Specification](CONSENSUS_SPEC.md) | CometBFT consensus, determinism, and reward execution |
| [Security Roadmap](SECURITY_ROADMAP.md) | Security architecture, threat model, limitations, and roadmap |
| [Testnet Guide](TESTNET_GUIDE.md) | Earlier public testnet documentation |
| [Sales Summary](SALES_SUMMARY.md) | Acquisition overview and indicative valuation |
| [Pitch Deck](PITCH_DECK.md) | Project presentation |
| [Tokenomics](tokenomics.json) | Proposed tokenomics design |
| [Economic Simulation](simulation_v0.3.py) | Simulation material |

---

**Posithron Protocol — Where Intelligence Meets Energy.**
