# ⚛️ Posithron Protocol

---

<p align="center">
  <img src="Posithron_logo.png" alt="Posithron Logo" width="300"/>
</p>

🌐 **[Pioneering Testnet Dashboard](http://2.31.176.251)** · 🧪 **[Testnet Guide](TESTNET_GUIDE.md)** · 📄 **[Whitepaper](Posithron_whitepaper.md)** · 📊 **[Pitch Deck](PITCH_DECK.md)** · 🏗️ **[Architecture](ARCHITECTURE.md)** · ⚙️ **[Consensus Spec](CONSENSUS_SPEC.md)** · 🔐 **[Security Roadmap](SECURITY_ROADMAP.md)** · 💼 **[Sales Summary](SALES_SUMMARY.md)**

![Posithron Live Dashboard](dashboard-live.png)

### Beyond Energy-Wasting Proof-of-Work
**A Layer-1 Blockchain Connecting Renewable Energy Contributions with Useful AI Computation**

---

Posithron is a Layer-1 blockchain project built on **Cosmos SDK v0.55** and powered by **CometBFT BFT consensus**.

Its vision is to explore an application-level economic model connecting renewable energy contributions with useful AI computation.

Rather than treating energy and computation as isolated resources, Posithron explores a framework in which both can participate in a shared, programmable economic architecture.

The project's quantum-inspired terminology refers to its mathematical and economic design concepts. It does not imply quantum-computing hardware or quantum-secured blockchain consensus.

The **Pioneering Live Testnet** remains online and continues to produce blocks. It has produced more than **502,000 blocks** and represents the project's pioneering software generation.

Separately, the updated acquisition source has demonstrated block production, block finalization, and application state commitment in a controlled development environment.

---

## 🌌 1. Project Overview

Posithron is a Cosmos SDK-based Layer-1 blockchain project designed to connect two increasingly important resources: artificial intelligence computation and renewable energy production.

Its central concept is to bring useful AI workloads and renewable energy contributions into a shared, programmable economic framework.

The project combines:

- **AI Utility:** Recording and evaluating AI-related computational work.
- **Renewable Energy:** Representing energy-related contributions through on-chain records.
- **Interference-Based Economics:** Connecting AI-related and energy-related input streams through a mathematical economic-score model.
- **Modular Architecture:** Providing dedicated application modules for task workflows, economic calculations, and supporting protocol functionality.

The project's Proof of Useful Observation (PoUO) is an application-level economic framework. It does not replace CometBFT or independently determine blockchain consensus.

---

## ⚙️ 2. Blockchain Architecture: CometBFT + Economic Layer

Posithron uses **Cosmos SDK v0.55** and **CometBFT Byzantine Fault Tolerant (BFT) consensus**.

These components serve different responsibilities:

- **CometBFT:** Block proposal, validator coordination, consensus, and block finality.
- **Cosmos SDK Application:** Transaction processing, module execution, and application-state management.
- **Posithron Economic Layer:** Contribution evaluation, economic-score calculation, and application-level economic interactions.

### Interference-Based Economic Model

The documented economic expression is:

\[
R = (\alpha A + \beta B) + \gamma \cdot 2\sqrt{AB}\cos(\phi)
\]

Where:

- **A:** AI-related contribution input, supplied through `AiQuality`.
- **B:** Energy-related input, derived from the submitting creator's Energy Records.
- **α and β:** Weighting parameters for the two contribution streams.
- **γ:** Interaction-term parameter.
- **φ:** Phase input used in the cosine term.

The expression describes the economic-score calculation. In the updated acquisition source, the resulting `rewardInt` is a scaled and truncated integer score, with applicable score adjustments.

The current implementation does not establish a shared normalization standard or a defined physical unit for the energy input values. The model requires further calibration, simulation, and validation.

### Economic Score vs. Actual Task Payment

The updated `SubmitResult` execution path separates the calculated economic score from the actual task payment:

- **`rewardInt`** is an economic score recorded in the execution event. It is not itself the amount transferred to an Agent or Energy Node.
- **`task.Bounty`** is the predefined task bounty used by the actual payment operation.

The `SubmitResult` payment operation does not transfer `rewardInt`.

When an Energy Node is associated with a submission, the applicable `task.Bounty` is conditionally distributed:

- **70%** to the Agent.
- **30%** to the associated Energy Node.

This distribution applies to the actual task bounty, not to the calculated economic score.

The Interference module also includes a separate reward-calculation path. That path is independent of the `SubmitResult` payment operation and does not determine the transfer of `task.Bounty`.

---

## 🔀 3. Economic Model and Reward Mechanisms

The updated economic architecture includes several interconnected mechanisms:

- **Interference:** An economic-score calculation connecting AI-related and energy-related contribution inputs.
- **Entanglement:** Supports the association of AI and Energy participants. When an Energy Node is associated with a submission, the implemented 70/30 distribution applies to the predefined `task.Bounty`.
- **Heisenberg:** Conditional cross-dampening between AI-related and energy-related inputs. It is not a mathematical guarantee that the two inputs become balanced.
- **Lambda:** An energy-side computational floor. It can produce a positive effective energy value even when no Energy Records are submitted; it is not proof of physical energy production.
- **Tunneling:** Applies a +10% adjustment to the economic score in the updated `SubmitResult` execution path.
- **Hawking:** Applies a -5% adjustment to the economic score in the updated `SubmitResult` execution path. Its separate `EvaporateStake` operation burns stake and is distinct from this score adjustment.
- **Casimir:** Applies a conditional +5% adjustment to the economic score when an active PresenceRecord is found for the submitting creator.

### Scope of Economic Adjustments

Tunneling, Hawking, and Casimir adjustments affect the economic-score path. They do not directly increase or decrease the predefined `task.Bounty` payment.

The 70/30 allocation applies to the actual task bounty, not to `rewardInt`.

These mechanisms form part of the project's broader economic design. Their long-term incentive effects and real-world performance require further simulation, stress testing, and validation.

---

## 🏗️ 4. Modular Architecture

Posithron is structured as a modular Cosmos SDK blockchain, with dedicated modules for its core functionality.

### Core Modules

**1. Cognition (`x/cognition`)**

Manages AI-related tasks, result submission, and bounty workflows.

**2. GreenEnergy (`x/greenenergy`)**

Provides the on-chain structure for energy-related contribution records.

**3. Interference (`x/interference`)**

Implements a separate economic reward-calculation path. This path is independent of the `SubmitResult` payment operation.

**4. Entanglement (`x/entanglement`)**

Supports pairing AI and Energy participants within the economic architecture. When an Energy Node is associated with a submission, the implemented 70/30 distribution applies to the predefined `task.Bounty`: 70% to the Agent and 30% to the Energy Node.

**5. Posithron (`x/posithron`)**

Provides foundational chain functionality and project-specific parameters.

### Network and Economic Modules

**6. Hawking (`x/hawking`)**

Implements stake-management functionality. In the updated `SubmitResult` economic path, it also applies a -5% adjustment to `rewardInt`. Its separate `EvaporateStake` operation burns stake through the bank module.

**7. Heisenberg (`x/heisenberg`)**

Implements conditional cross-dampening between AI-related and energy-related inputs in the updated economic calculation path. It is not a mathematical guarantee of balanced inputs.

**8. Casimir (`x/casimir`)**

Applies a conditional +5% adjustment to the economic score when an active PresenceRecord is found for the submitting creator in the updated `SubmitResult` path. It is not a baseline task-payout mechanism.

**9. Tunneling (`x/tunneling`)**

Applies a +10% adjustment to the economic score in the updated `SubmitResult` path.

### Randomness and Participation

**10. QRNG (`x/qrng`)**

Provides hash-based, quantum-inspired functionality. It should not be interpreted as a hardware quantum random number generator or a standard Verifiable Random Function (VRF).

**11. AIWork (`x/aiwork`)**

A Legacy module retained in the codebase. Its planned deprecation or neutralization is documented in the development roadmap.

**Important:** `AIWork` is the only module currently classified as Legacy. `Cognition` and `Entanglement` are active modules.

For the detailed module organization and transaction execution flow, see [ARCHITECTURE.md](ARCHITECTURE.md).

---

## 🔐 5. Randomness and Deterministic Execution

The updated acquisition source documents a deterministic hash-based phase derivation using:

```text
SHA256(TaskID + AppHash + BlockHeight)
```

This operation derives a deterministic hash value from the specified inputs.

It should be understood as **Deterministic Hash-Based Derivation**, not as a standard Verifiable Random Function (VRF).

The current documented implementation does not establish a cryptographic VRF proof or guarantee unbiased, unpredictable, or manipulation-resistant randomness.

Similarly, the `QRNG` module uses blockchain-related hash inputs. Its name reflects the project's quantum-inspired terminology and does not indicate the presence of dedicated quantum hardware.

### Deterministic Economic Arithmetic

The updated acquisition source includes improvements in the identified economic calculation path through:

- `cosmossdk.io/math.LegacyDec`
- `ApproxSqrt()` with error handling.
- A custom `deterministicCos()` implementation based on a five-term Taylor-series approximation.

These improvements are designed to reduce the risk of floating-point-related validator divergence in the relevant calculation path.

They should not be interpreted as a claim that every floating-point operation throughout the entire codebase has been eliminated.

Further repository-wide verification and cross-architecture testing remain part of the security roadmap.

---

## 🧪 6. Testnet History and Updated Development Status

Posithron has an earlier public testnet history and a separately maintained updated acquisition source.

### Earlier Public Testnet

The Pioneering Live Testnet has produced more than **502,000 blocks**.

This historical operational record belongs to an earlier software generation of the project.

Its deployment consisted of four validator processes running on a single server. It should not be interpreted as a geographically distributed validator network or as evidence of production-level decentralization.

![Pioneering Live Testnet Dashboard](dashboard-live.png)

### Updated Acquisition Source

The updated acquisition source has separately been executed in a controlled development environment, demonstrating:

- Block production.
- Block finalization.
- Application state commitment.

The updated source has intentionally not been deployed to the publicly accessible testnet server.

The public testnet remains on the earlier software version. This separation is a deliberate security and confidentiality decision; it does not indicate that the updated source is unbuilt or unexecuted.

The historical testnet performance should not be treated as independent validation of the updated acquisition source.

The earlier public testnet has documented transaction-level demonstrations involving Create Task, Record Energy, Entangle Nodes, and Submit Result. These demonstrations belong to the earlier public testnet generation and should not be interpreted as full end-to-end transaction validation of the updated acquisition source.

For the public testnet instructions and available transaction evidence, see [TESTNET_GUIDE.md](TESTNET_GUIDE.md).

---

## 🛡️ 7. Security Status and Development Roadmap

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
- The historical public testnet is based on an earlier software generation.
- The updated acquisition source has not been deployed to the public testnet.
- The earlier public testnet infrastructure used four processes on a single server.
- No independent third-party security audit has been completed.
- No active public Bug Bounty program is claimed.
- The project is not represented as production-ready Mainnet software.
- Further economic simulation, adversarial testing, and cross-architecture validation remain necessary.
- Privacy technologies such as ZKP, ZKML, and TEE are not represented as implemented features.
- The current implementation does not establish a shared normalization standard or a defined physical unit for the energy input values.
- Further review of input limits and overflow safeguards remains necessary.

### Future Security and Development Work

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

## 💼 8. Project Acquisition

**Posithron Protocol is available for strategic acquisition.**

This is an opportunity to acquire an existing blockchain architecture, source-code asset, economic design, and technical documentation rather than begin the development process from zero.

The project is intended as a strategic foundation for a blockchain, AI infrastructure, renewable-energy, or Web3 development team seeking to evaluate, integrate, and further develop the concept.

### Current Asking Price

**USD 80,000 — Firm Asking Price (No OBO).**

### Acquisition Materials

Subject to the agreed transaction and due-diligence process, the acquisition package may include:

- Project source code.
- Relevant repositories and available development history.
- Modular blockchain architecture.
- Technical specifications and project documentation.
- Economic model and proposed tokenomics materials.
- Testnet and development documentation.
- Project brand and visual assets.
- Technical handover support as agreed.

The project is offered in its current development state, with its implemented components, documented limitations, and future development roadmap.

It is not represented as an independently audited, production-ready turnkey Mainnet system.

For acquisition details, see:

👉 [SALES_SUMMARY.md — Sales Summary and Asking Price](SALES_SUMMARY.md)

👉 [TERM SHEET.md — Preliminary Acquisition Terms](<TERM SHEET.md>)

---

## 📚 9. Project Documentation

| Document | Description |
|---|---|
| [Whitepaper](Posithron_whitepaper.md) | Project vision, economic concepts, and overall design |
| [Architecture](ARCHITECTURE.md) | Modular architecture, system layers, and application execution |
| [Consensus Specification](CONSENSUS_SPEC.md) | CometBFT consensus, determinism, and reward execution |
| [Security Roadmap](SECURITY_ROADMAP.md) | Security architecture, threat model, limitations, and roadmap |
| [Testnet Guide](TESTNET_GUIDE.md) | Earlier public testnet documentation and transaction instructions |
| [Sales Summary](SALES_SUMMARY.md) | Acquisition overview and asking price |
| [Pitch Deck](PITCH_DECK.md) | Project presentation for potential acquirers |
| [Term Sheet](<TERM SHEET.md>) | Preliminary strategic asset acquisition terms |

---

**Posithron Protocol — Where Intelligence Meets Energy.**
