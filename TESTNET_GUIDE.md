# Posithron Testnet Guide

**Pioneering Live Testnet — Earlier Software Generation**

Welcome to the Posithron Testnet! This guide explains how to connect to the publicly accessible testnet, request test tokens, and interact with the network.

> **Important — Version Distinction:** This public testnet represents an earlier software generation of Posithron. It is not the updated acquisition-ready source. The updated source has been executed separately in a controlled development environment and has not been deployed to this public testnet.

---

## 🌐 Network Information

| Parameter | Value |
|---|---|
| **Chain ID** | `posithron-multi` |
| **Denomination** | `stake` (testnet placeholder) |
| **Address Prefix** | `cosmos` |
| **RPC Endpoint** | `http://2.31.176.251:26657` |
| **Faucet** | `POST http://2.31.176.251/faucet/` |
| **Dashboard** | `http://2.31.176.251` |
| **Block Time** | Approximately 5 seconds |
| **Validator Processes** | 4 (single-server deployment) |
| **Block Height** | 546,000+ (December 2026 snapshot) |

> **Note:** The public testnet uses the placeholder denomination `stake`. The future token ticker `PSTN` is not active on this testnet.

---

## 🛡️ Verify the Network is Live

Before interacting with the network, you can verify that it is actively producing blocks.

**1. Check the current block height:**

```bash
curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'
```

**2. Check block production:**

Run the following command twice, approximately five seconds apart:

```bash
echo "Block 1:"
curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'

sleep 5

echo "Block 2 (after 5s):"
curl -s http://2.31.176.251:26657/status | jq '.result.sync_info.latest_block_height'
```

If the second number is higher, the network is actively producing blocks.

**3. Check the validator count:**

```bash
curl -s http://2.31.176.251:26657/validators | jq '.result.validators | length'
```

The documented deployment consists of four validator processes.

**Historical Network Record:** The earlier public testnet has produced more than **546,000 blocks** and remains operational as of the December 2026 reporting period.

---

## 🚰 Step 1: Get Test Tokens

The public testnet provides a Faucet API for requesting test tokens.

Send a POST request with your Cosmos address:

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"address": "<your-cosmos-address>"}' \
  http://2.31.176.251/faucet/
```

**Example:**

```bash
curl -X POST \
  -d '{"address": "cosmos12s6exhvncklt6k40wg3gy72ga5u3aztynqhlrw"}' \
  http://2.31.176.251/faucet/
```

**Example response:**

```json
{
  "status": "ok",
  "output": "...txhash: ..."
}
```

**Faucet allocation:** 1,000,000 `stake` per request, subject to availability.

> **Note:** Test tokens have no real monetary value. The Faucet is rate-limited and may be temporarily unavailable during maintenance.

---

## 🛠️ Step 2: Build the Binary (Authorized Developers)

The Posithron source repository is private. Developers with authorized repository access can build the binary from source.

**Requirements:**
- Go 1.26+
- The `buf` tool for Protocol Buffer generation, when required.

**Build from source:**

```bash
git clone <authorized-repository-url>
cd posithron_chain

go build -o posithrond ./cmd/posithrond

chmod +x posithrond

./posithrond --help
```

The repository URL is provided to authorized developers through the project's access arrangements.

The resulting binary is compiled for the target architecture of the build environment.

---

## ⚙️ Step 3: Configure the CLI

Before sending transactions or querying the network, configure the CLI to connect to the public testnet.

### Option A: Configure `client.toml`

Edit:

```bash
~/.posithron/config/client.toml
```

Set:

```toml
chain-id = "posithron-multi"
node = "tcp://2.31.176.251:26657"
```

After saving the configuration, query commands can use the configured public RPC without repeatedly specifying the node.

### Option B: Specify the Node Explicitly

For transactions, use both `--node` and `--chain-id`:

```bash
./posithrond tx ... \
  --node http://2.31.176.251:26657 \
  --chain-id posithron-multi
```

For queries, use `--node`:

```bash
./posithrond query ... \
  --node http://2.31.176.251:26657
```

> **Important:** Query commands typically do not accept `--chain-id`. Use `--node` for queries and both flags for transactions.

---

## ✅ Step 4: Create a Task — Cognition Module

Create a task with a bounty for AI agents:

```bash
./posithrond tx cognition create-task "Analyze Q4 data" 100stake \
  --from <your-key-name> \
  --chain-id posithron-multi \
  --node http://2.31.176.251:26657 \
  --keyring-backend test \
  --yes --gas 200000 --gas-prices 0.1stake
```

Replace `<your-key-name>` with the name of the local key you intend to use.

The task identifier returned by the transaction is used when submitting the result.

---

## ⚡ Step 5: Record Green Energy

Record an energy-related contribution:

```bash
./posithrond tx greenenergy record-energy 500 "solar" \
  --from <your-key-name> \
  --chain-id posithron-multi \
  --node http://2.31.176.251:26657 \
  --keyring-backend test \
  --yes --gas 200000 --gas-prices 0.1stake
```

**Input fields:**

- `amount`: An integer value.
- `source`: A string identifying the energy source, such as `solar`.

**Unit clarification:** The `amount` field is an integer in the current testnet implementation. No physical energy unit such as kWh is defined for this field.

---

## 🔗 Step 6: Entangle Nodes

Pair an existing AI Node with an existing Energy Node:

```bash
./posithrond tx entanglement entangle-nodes <ai-node-address> <energy-node-address> \
  --from <your-key-name> \
  --chain-id posithron-multi \
  --node http://2.31.176.251:26657 \
  --keyring-backend test \
  --yes --gas 200000 --gas-prices 0.1stake
```

Both addresses must correspond to valid nodes available on the network.

### Verified 70/30 Reward Sharing

The conditional reward-sharing mechanism was tested on the public testnet.

When an Energy Node is associated with a submission:

- **70%** of the applicable bounty is allocated to the Agent.
- **30%** is allocated to the associated Energy Node.

For the verified test involving a `100 stake` bounty, the Energy Node received `30 stake` and the Agent received `70 stake` before accounting for transaction fees.

This allocation applies conditionally when the Energy Node is associated with the submission.

---

## 📝 Step 7: Submit an AI Result

Submit the result for an existing task:

```bash
./posithrond tx cognition submit-result <task-id> "The analyzed Q4 data shows..." \
  --from <your-key-name> \
  --chain-id posithron-multi \
  --node http://2.31.176.251:26657 \
  --keyring-backend test \
  --yes --gas 200000 --gas-prices 0.1stake
```

Replace `<task-id>` with the actual identifier of the task.

Use the appropriate local signing key for the submitting Agent.

---

## 🔍 Step 8: Query the Network

The following commands can be used to inspect network records and account balances.

```bash
# List tasks
./posithrond query cognition list-task-record \
  --node http://2.31.176.251:26657

# List energy records
./posithrond query greenenergy list-energy-record \
  --node http://2.31.176.251:26657

# Check account balance
./posithrond query bank balances <your-address> \
  --node http://2.31.176.251:26657

# Check trust records
./posithrond query tunneling list-trust-record \
  --node http://2.31.176.251:26657

# Check validators
./posithrond query staking validators \
  --node http://2.31.176.251:26657
```

### Verify a Transaction

To inspect a transaction using its hash:

```bash
./posithrond query tx <transaction-hash> \
  --node http://2.31.176.251:26657 \
  --output json
```

---

## 📊 Step 9: Watch the Dashboard

Open the public dashboard to observe block production and network activity:

**Dashboard:** http://2.31.176.251

The dashboard represents the Pioneering Live Testnet and its earlier software generation.

---

## 🧪 What You Can Test

The following operations have been exercised on the public testnet:

- ✅ **Create tasks** using the Cognition module.
- ✅ **Record energy-related contributions** using the GreenEnergy module.
- ✅ **Entangle Nodes** using the Entanglement module.
- ✅ **Submit task results** using the Cognition module.
- ✅ **Observe conditional 70/30 reward sharing** between an Agent and an associated Energy Node.
- ✅ **Query network records, account balances, and validators.**
- ✅ **Monitor live block production** through the public RPC and dashboard.

### Verified Public Testnet Transactions

The following transaction hashes correspond to the reported testnet execution sequence:

| Operation | Transaction Hash |
|---|---|
| Create Task | `26190D473B4B66793BEE431F7EF988F821CE8901C65F6BB31B6EFA2608AF9C6A` |
| Record Energy | `AF8F362DB97DAADAC7AACA3FEC6AE2C32FCAF65C7E7378D7321943DBAB16D0FA` |
| Entangle Nodes | `5A7F489EFB5C548219658CC14B1C1E3A4475CF8CA1CA13074C268F3997D16745` |
| Submit Result | `89A7135A81441BF7FDB3853B4EFC4C84B61AD66EEB4AD43802CBABE2CE6461EE` |

These transaction identifiers can be used with the `query tx` command above to inspect the recorded transactions.

---

## 🔐 Security Notes

- ⚠️ This is a testnet. **Do not use real funds.**
- ⚠️ All four validator processes currently run on a single server, creating a single point of failure.
- ⚠️ No independent third-party security audit has been performed.
- ⚠️ The public testnet represents an earlier software generation.
- ⚠️ The updated acquisition source is maintained separately and has not replaced the public testnet.
- ⚠️ The testnet denomination `stake` has no real monetary value.
- ⚠️ Never share private keys, passwords, or wallet credentials when interacting with the testnet.

---

## 🛠️ Troubleshooting

**RPC unreachable?**

Check the network using the `curl` commands in the Verify the Network is Live section.

**Transaction fails?**

Check:
- Your account balance.
- The transaction arguments.
- The selected signing key.
- The gas limit and gas price.
- The connection to the public RPC.

**Faucet unavailable?**

The Faucet is rate-limited. Try again later.

**Proto generation issues?**

Ensure that the required `buf` tool is installed and use the generation configuration available in the authorized source repository.

---

## 📚 References

- 🏗️ Architecture: `ARCHITECTURE.md`
- ⚙️ Consensus Specification: `CONSENSUS_SPEC.md`
- 🔐 Security Roadmap: `SECURITY_ROADMAP.md`
- 📄 Whitepaper: `Posithron_whitepaper.md`
- 💼 Sales Summary: `SALES_SUMMARY.md`

---

**Happy Testing! ⚛️**

**Posithron Protocol — Where Intelligence Meets Energy.**
