# Posithron Testnet Guide

Welcome to the Posithron Testnet! This network is running 24/7 on a dedicated Hetzner server, allowing you to interact with 11 custom Cosmos SDK modules.

---

## 🌐 Network Information

- **Live Dashboard:** http://2.31.176.251
- **RPC Endpoint:** http://2.31.176.251:26657
- **Chain ID:** posithron-multi
- **Denom:** stake (testnet placeholder)
- **Token Ticker (future):** PSTN
- **Address Prefix:** cosmos (current testnet)
- **Block Time:** ~5 seconds

---

## 🛡️ How to Verify the Network is Live (Before You Start)

You can verify that the network is actively producing blocks without needing any special access. Run these commands in your terminal:

**1. Check the current block height:**
curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'

**2. Check if blocks are actively being produced (run this twice, 5 seconds apart):**
echo "Block 1:"; curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'; sleep 5; echo "Block 2 (after 5s):"; curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'
*If the second number is higher, the network is live.*

**3. Check the number of active validators:**
curl -s http://2.31.176.251:26657/validators | jq '.result.validators | length'
*You should see 4.*

---

## 🚰 Step 1: Get Test Tokens

There is no public faucet deployed on this testnet. To request test tokens:
1. Send your wallet address (starting with cosmos1...) to the maintainer via GitHub Issues.
2. You will receive test tokens for development purposes.

> **Note:** Test tokens have no real monetary value.

---

## 🛠️ Step 2: Install the Binary (For Developers)

Clone the repository and build the binary:

git clone https://github.com/manourbakhsh-cyber/Posithron.git
cd Posithron/posithron_chain
go build -o posithrond ./cmd/posithrond
chmod +x posithrond
./posithrond --help

**Requirements:** Go 1.26+ and the buf tool for proto generation (if modifying protos).

---

## ✅ Step 3: Create a Task (Cognition Module)

Create a task with a bounty for AI agents:

./posithrond tx cognition create-task "Analyze Q4 data" 100stake --assigned-agent <your-agent-address> --from <your-key-name> --chain-id posithron-multi --keyring-backend test --yes --gas 200000 --gas-prices 0.1stake

> **Optional:** If you include the --assigned-agent flag, only that specific address will be able to submit the result. If you omit it, anyone can submit.

---

## ⚡ Step 4: Record Green Energy

Record your renewable energy production:

./posithrond tx greenenergy record-energy 500 "solar" --from <your-key-name> --chain-id posithron-multi --keyring-backend test --yes --gas 200000 --gas-prices 0.1stake

---

## 🔗 Step 5: Entangle Nodes

Pair an AI node with an Energy node to share rewards (70/30 split):

./posithrond tx entanglement entangle-nodes <ai-node-address> <energy-node-address> --from <your-key-name> --chain-id posithron-multi --keyring-backend test --yes --gas 200000 --gas-prices 0.1stake

---

## 📝 Step 6: Submit an AI Result

Submit the result of a task you have been assigned to:

./posithrond tx cognition submit-result <task-id> "The analyzed Q4 data shows..." --ai-quality 0.95 --from <your-key-name> --chain-id posithron-multi --keyring-backend test --yes --gas 200000 --gas-prices 0.1stake

> **Note:** The --ai-quality flag accepts a decimal value (e.g., 0.95). Values below the theta parameter (default 0.7) or negative values will be rejected.

---

## 🔍 Step 7: Query the Network

- List tasks: ./posithrond query cognition list-task-record
- List energy records: ./posithrond query greenenergy list-energy-record
- Check balance: ./posithrond query bank balances <your-address>
- Check reward records: ./posithrond query interference list-reward-record
- Check trust scores: ./posithrond query tunneling list-trust-record

---

## 📊 Step 8: Watch the Dashboard

Open the live dashboard to see blocks and network activity in real-time:

👉 **http://2.31.176.251**

---

## 🧪 What You Can Test

- ✅ **Create tasks** and submit results (with access control via --assigned-agent).
- ✅ **Record green energy** and see its effect on quantum-inspired rewards.
- ✅ **Entangle nodes** and observe the 70/30 bounty split.
- ✅ **Watch the Interference Reward** formula in action (deterministic LegacyDec math).
- ✅ **Observe the Hawking Evaporation** penalty (actual stake burning) on large nodes.
- ✅ **Verify determinism:** All reward calculations use fixed-point decimals (no float64).

---

## 🔐 Security Notes (Testnet)

- ⚠️ This is a testnet. **Do not use real funds.**
- ⚠️ All 4 validator processes currently run on a single server (single point of failure).
- ⚠️ No external audit has been performed yet.
- ✅ The code has been internally hardened (see SECURITY_ROADMAP.md).

---

## 🛠️ Troubleshooting

- **RPC unreachable?** Verify the server is running using the curl commands in Section 2.
- **Transaction fails?** Check your gas settings and balance.
- **Proto generation?** Use: ~/bin/buf generate --template proto/buf.gen.gogo.yaml

---

## 📚 References

- 🏗️ Architecture: ARCHITECTURE.md
- ⚙️ Consensus Spec: CONSENSUS_SPEC.md
- 🔐 Security Roadmap: SECURITY_ROADMAP.md
- 📄 Whitepaper: Posithron_whitepaper.md

---

**Happy Testing! ⚛️**
